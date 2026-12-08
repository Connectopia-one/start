import Link from "next/link";
import { notFound } from "next/navigation";
import { Header } from "@/components/Header";
import { getSessionProfile } from "@/lib/auth";
import {
  arenaRijen,
  arenaRijVan,
  extrasTekst,
  groepVan,
  knopjeVan,
  niveauVanKaart,
  soorten,
  spelGroepen,
  spelKaarten,
  spelletjesKopjes,
  vindSpel,
  type SpelGroep,
  type SpelKaart,
} from "@/inhoud/extras";

/*
  /extras/spellen: vier grote knoppen (Kim, 8 december 2026). Met `groep`
  toont dezelfde pagina wat achter één knop zit. De knop die open staat,
  blijft bovenaan zichtbaar, zodat je snel naar een andere groep springt.
  Teksten en indeling staan in inhoud/extras.ts.
*/

function spelHref(k: SpelKaart) {
  return k.niveauInSpel
    ? `/extras/${k.spel}?niveau=${k.niveauInSpel}`
    : `/extras/${k.spel}`;
}

const knopjeKleur: Record<ReturnType<typeof niveauVanKaart>, string> = {
  lager: "bg-[#fff6e6]",
  spark: "bg-[#f7f1ff]",
  boost: "bg-[#eef5ff]",
  beyond: "bg-[#eef8f1]",
  iedereen: "bg-paper",
};

function Knopjes({ kaarten }: { kaarten: SpelKaart[] }) {
  return (
    <div className="flex flex-wrap gap-2">
      {kaarten.map((k, i) => (
        <Link
          key={`${k.spel}-${k.niveauInSpel ?? i}`}
          href={spelHref(k)}
          title={k.niveau}
          className={`rounded-full border border-border px-3 py-1.5 text-sm font-medium text-forest-dark transition hover:border-forest ${knopjeKleur[niveauVanKaart(k)]}`}
        >
          {knopjeVan(k) || k.niveau}
        </Link>
      ))}
    </div>
  );
}

function Kaarten({ kaarten }: { kaarten: SpelKaart[] }) {
  return (
    <div className="mt-3 grid gap-4 sm:grid-cols-2">
      {kaarten.map((k, i) => {
        const spel = vindSpel(k.spel);
        return (
          <Link
            key={`${k.spel}-${k.niveauInSpel ?? i}`}
            href={spelHref(k)}
            className="flex flex-col rounded-xl border border-border bg-surface px-6 py-5 transition hover:border-forest hover:shadow-sm"
          >
            <span className="font-display text-lg font-semibold text-ink">
              <span aria-hidden>{spel?.icoon ?? "🎲"}</span> {spel?.titel ?? k.spel}
            </span>
            <span className="mt-2 inline-block self-start rounded-full bg-forest/10 px-3 py-1 text-sm font-semibold text-forest-dark">
              {k.niveau}
            </span>
            <span className="mt-2 block text-sm text-ink-dim">{k.tekst}</span>
          </Link>
        );
      })}
    </div>
  );
}

function Arenas({ kaarten }: { kaarten: SpelKaart[] }) {
  const volgorde = arenaRijen.map((r) => r.sleutel);
  const andere = Array.from(new Set(kaarten.map(arenaRijVan))).filter(
    (s) => !volgorde.includes(s),
  );
  const rijen = [
    ...arenaRijen,
    ...andere.map((s) => {
      const spel = vindSpel(s);
      return { sleutel: s, icoon: spel?.icoon ?? "🎲", naam: spel?.titel ?? s };
    }),
  ]
    .map((r) => ({ ...r, kaarten: kaarten.filter((k) => arenaRijVan(k) === r.sleutel) }))
    .filter((r) => r.kaarten.length > 0);

  return (
    <div className="mt-4 space-y-2">
      {rijen.map((r) => (
        <div
          key={r.sleutel}
          className="flex flex-col gap-2 rounded-xl border border-border bg-surface px-4 py-3 sm:flex-row sm:gap-4"
        >
          <div className="shrink-0 pt-1 font-semibold text-ink sm:w-56">
            <span aria-hidden>{r.icoon}</span> {r.naam}
          </div>
          <Knopjes kaarten={r.kaarten} />
        </div>
      ))}
    </div>
  );
}

export async function SpellenPagina({ groep }: { groep?: string }) {
  const actief = groep ? spelGroepen.find((g) => g.slug === groep) : undefined;
  if (groep && !actief) notFound();

  const session = await getSessionProfile();
  const info = soorten.find((s) => s.slug === "spellen")!;
  const perGroep = (g: SpelGroep) => spelKaarten.filter((k) => groepVan(k) === g);

  const kaarten = actief ? perGroep(actief.slug) : [];
  const rustig = kaarten.filter((k) => vindSpel(k.spel)?.rustig);
  const meer = kaarten.filter((k) => !vindSpel(k.spel)?.rustig);

  return (
    <>
      <Header naam={session?.profile?.full_name} rol={session?.profile?.role} />
      <main className="mx-auto w-full max-w-4xl flex-1 px-6 py-10">
        <Link href="/extras" className="text-sm text-forest-dark hover:underline">
          &larr; {extrasTekst.terug}
        </Link>
        <h1 className="mt-4 font-display text-2xl font-semibold text-ink">
          <span aria-hidden>{info.icoon}</span> {info.titel}
        </h1>
        {!actief && <p className="mt-2 max-w-2xl text-sm text-ink-dim">{info.tekst}</p>}

        <div className={`mt-6 grid gap-3 ${actief ? "grid-cols-2 sm:grid-cols-4" : "sm:grid-cols-2"}`}>
          {spelGroepen.map((g) => {
            const n = perGroep(g.slug).length;
            const aan = actief?.slug === g.slug;
            return (
              <Link
                key={g.slug}
                href={`/extras/spellen/${g.slug}`}
                aria-current={aan ? "page" : undefined}
                className={`flex flex-col rounded-2xl border-2 bg-surface transition hover:border-forest ${
                  aan ? "border-forest shadow-sm" : "border-border"
                } ${actief ? "px-4 py-3" : "px-6 py-6 hover:shadow-md"}`}
              >
                <span aria-hidden className={actief ? "text-2xl" : "text-4xl"}>
                  {g.icoon}
                </span>
                <span
                  className={`mt-2 font-display font-semibold text-ink ${actief ? "text-base" : "text-xl"}`}
                >
                  {g.titel}
                </span>
                {!actief && (
                  <>
                    <span className="mt-1 block text-sm text-ink-dim">{g.kort}</span>
                    <span className="mt-4 text-sm font-semibold text-forest-dark">
                      Bekijk ze ({n}) &rarr;
                    </span>
                  </>
                )}
              </Link>
            );
          })}
        </div>

        {actief && (
          <section className="mt-10">
            <h2 className="font-display text-xl font-semibold text-ink">
              <span aria-hidden>{actief.icoon}</span> {actief.titel}
            </h2>
            <p className="mt-1 max-w-2xl text-sm text-ink-dim">{actief.tekst}</p>

            {actief.slug === "arenas" && <Arenas kaarten={kaarten} />}
            {(actief.slug === "quizzen" || actief.slug === "uitdagingshoek") && (
              <Kaarten kaarten={kaarten} />
            )}
            {actief.slug === "spelletjes" && (
              <>
                {rustig.length > 0 && (
                  <>
                    <h3 className="mt-6 font-display text-base font-semibold text-forest-dark">
                      {spelletjesKopjes.rustig}
                    </h3>
                    <p className="text-sm text-ink-dim">{spelletjesKopjes.rustigUitleg}</p>
                    <Kaarten kaarten={rustig} />
                  </>
                )}
                {meer.length > 0 && (
                  <>
                    <h3 className="mt-8 font-display text-base font-semibold text-forest-dark">
                      {spelletjesKopjes.meer}
                    </h3>
                    <Kaarten kaarten={meer} />
                  </>
                )}
              </>
            )}
          </section>
        )}
      </main>
    </>
  );
}
