import { notFound } from "next/navigation";
import { requireStaff } from "@/lib/auth";
import { createClient } from "@/lib/supabase/server";
import { Header } from "@/components/Header";
import { Aanwezigheid, AanwezigheidStand } from "@/components/Aanwezigheid";
import {
  ACTIVITEITVELDEN,
  datumTekst,
  leeftijd,
  type Activiteit,
} from "@/lib/activiteiten";
import { alleAanwezig } from "@/app/beheer/activiteiten/actions";
import { createAdminClient } from "@/lib/supabase/admin";
import { FicheRegels } from "@/components/FicheRegels";
import { KINDVELDEN, samen, type Kind } from "@/lib/kind";
import { inschrijvingenVanDag } from "@/lib/kampdagen";
import { zetIngeschrevenenErop, zetZonderFicheErop } from "../actions";

export const dynamic = "force-dynamic";

type Deelname = {
  kind_id: string;
  notitie: string | null;
  aanwezig: boolean | null;
};
type KindRij = Kind & { profile_id: string };

/*
  Aanduiden wie er was, op één dag.

  Dit scherm is voor een begeleider met een gsm in de hand: namen, twee
  knopjes, en de notitie van die dag als er een staat. Sinds 8 december 2026
  is dit ook de kamplijst van het team (Kim: "mijn geleiders kunnen de
  lijsten van de kampen en de aanwezigheden niet bekijken"): per kind het
  gezin met het nummer, allergie en medicatie in het rood, en de hele fiche
  achter "Fiche bekijken", zodat de lijst toch kort blijft. Daaronder wie
  ingeschreven is maar nog niet op de lijst staat. Geen bedragen en niets
  over betalen: dat blijft bij Kim.
*/
export default async function TeamAanwezigheid({
  params,
  searchParams,
}: {
  params: Promise<{ id: string }>;
  searchParams: Promise<{ fout?: string; succes?: string }>;
}) {
  const { id } = await params;
  const { fout, succes } = await searchParams;
  const session = await requireStaff();
  const naam = session.profile?.full_name ?? session.email ?? "";
  const rol = session.profile?.role ?? "ouder";

  const supabase = await createClient();
  const [{ data: activiteitData }, { data: deelnamesData }] = await Promise.all(
    [
      supabase
        .from("activiteiten")
        .select(ACTIVITEITVELDEN)
        .eq("id", id)
        .maybeSingle(),
      supabase
        .from("deelnames")
        .select("kind_id, notitie, aanwezig")
        .eq("activiteit_id", id),
    ],
  );

  if (!activiteitData) notFound();
  const activiteit = activiteitData as Activiteit;
  const deelnames = (deelnamesData ?? []) as Deelname[];

  const { data: kinderenData } = await supabase
    .from("kinderen")
    .select(`${KINDVELDEN}, profile_id`)
    .order("naam");

  const kinderen = ((kinderenData ?? []) as unknown as KindRij[]).filter((kind) =>
    deelnames.some((d) => d.kind_id === kind.id),
  );
  const deelnameVan = new Map(deelnames.map((d) => [d.kind_id, d]));
  const nietAangeduid = deelnames.filter((d) => d.aanwezig === null).length;
  const aanwezigen = deelnames.filter((d) => d.aanwezig !== false).length;
  const terug = `/team/aanwezigheden/${id}`;

  /* De naam en het nummer van het gezin: dat mag het team niet zelf uit de
     databank lezen, dus halen we enkel die twee velden op, na requireStaff. */
  const db = createAdminClient();
  const { data: gezinnenData } = await db
    .from("profiles")
    .select("id, full_name, telefoon")
    .in("id", [...new Set(kinderen.map((k) => k.profile_id))]);
  const gezinnen = new Map(
    (
      (gezinnenData ?? []) as {
        id: string;
        full_name: string | null;
        telefoon: string | null;
      }[]
    ).map((g) => [g.id, g]),
  );

  /* Wie voor deze dag inschreef maar nog niet op de lijst staat. */
  const { nogNietErop, zonderFiche } = await inschrijvingenVanDag(
    activiteit.naam,
    new Set(deelnames.map((d) => d.kind_id)),
  );

  return (
    <>
      <Header
        naam={naam}
        rol={rol}
        terugHref="/team/aanwezigheden"
        terugLabel="Aanwezigheden"
      />
      <main className="mx-auto w-full max-w-xl flex-1 px-6 py-10">
        <h1 className="font-display text-2xl font-semibold text-ink">
          {activiteit.naam}
        </h1>
        <p className="mt-1 text-sm text-ink-dim">
          {datumTekst(activiteit.datum)}
          {activiteit.plaats && ` · ${activiteit.plaats}`}
        </p>
        {kinderen.length > 0 && (
          <p className="mt-0.5 text-sm text-ink-dim">
            <AanwezigheidStand
              aanwezigen={aanwezigen}
              nietAangeduid={nietAangeduid}
            />
          </p>
        )}

        {fout && (
          <p className="mt-4 rounded-md bg-danger/10 px-3 py-2 text-sm text-danger">
            {fout}
          </p>
        )}

        {succes && (
          <p className="mt-4 rounded-md bg-forest/10 px-3 py-2 text-sm text-forest-dark">
            {succes}
          </p>
        )}

        {kinderen.length === 0 && nogNietErop.length === 0 && zonderFiche.length === 0 && (
          <p className="mt-6 text-sm text-ink-dim">
            Er staat nog geen kind op deze dag.
          </p>
        )}

        {nogNietErop.length > 0 && (
          <section className="mt-6 rounded-lg border border-forest/30 bg-forest/5 p-4 text-sm">
            <p className="font-medium text-ink">
              Ingeschreven, maar nog niet op de lijst
            </p>
            <p className="mt-1 text-ink-dim">
              {nogNietErop.map((k) => k.naam).join(", ")}
            </p>
            <form action={zetIngeschrevenenErop} className="mt-3">
              <input type="hidden" name="activiteit_id" value={id} />
              <button
                type="submit"
                className="rounded-md bg-forest px-3 py-1.5 text-sm font-medium text-white hover:bg-forest-dark"
              >
                Zet ze op de lijst
              </button>
            </form>
          </section>
        )}

        {nietAangeduid > 0 && (
          <form action={alleAanwezig} className="mt-6">
            <input type="hidden" name="activiteit_id" value={id} />
            <input type="hidden" name="terug" value={terug} />
            <button
              type="submit"
              className="rounded-md border border-forest px-3 py-1.5 text-sm font-medium text-forest-dark hover:bg-forest/10"
            >
              Iedereen op aanwezig zetten
            </button>
            <p className="mt-1.5 text-xs text-ink-dim">
              Daarna vink je enkel nog af wie er niet was.
            </p>
          </form>
        )}

        <ul className="mt-6 space-y-2">
          {kinderen.map((kind) => {
            const deelname = deelnameVan.get(kind.id);
            const jaar = leeftijd(kind.geboortedatum);
            return (
              <li
                key={kind.id}
                className="flex flex-wrap items-center justify-between gap-3 rounded-lg border border-border bg-surface p-4"
              >
                <div>
                  <p className="font-medium text-ink">
                    {kind.naam}
                    {jaar !== null && (
                      <span className="ml-2 text-xs font-normal text-ink-dim">
                        {jaar} jaar
                      </span>
                    )}
                  </p>
                  {samen(
                    gezinnen.get(kind.profile_id)?.full_name,
                    gezinnen.get(kind.profile_id)?.telefoon,
                  ) && (
                    <p className="mt-0.5 text-xs text-ink-dim">
                      {samen(
                        gezinnen.get(kind.profile_id)?.full_name,
                        gezinnen.get(kind.profile_id)?.telefoon,
                      )}
                    </p>
                  )}
                  {(kind.allergieen || kind.medicatie) && (
                    <p className="mt-0.5 text-xs font-medium text-danger">
                      {[
                        kind.allergieen && `Allergie: ${kind.allergieen}`,
                        kind.medicatie && `Medicatie: ${kind.medicatie}`,
                      ]
                        .filter(Boolean)
                        .join(" · ")}
                    </p>
                  )}
                  {deelname?.notitie && (
                    <p className="mt-0.5 text-xs text-ink-dim">
                      {deelname.notitie}
                    </p>
                  )}
                  <details className="mt-1 text-xs">
                    <summary className="cursor-pointer text-forest-dark">
                      Fiche bekijken
                    </summary>
                    <div className="mt-1">
                      <FicheRegels kind={kind} />
                    </div>
                  </details>
                </div>
                <Aanwezigheid
                  activiteitId={id}
                  kindId={kind.id}
                  waarde={deelname?.aanwezig ?? null}
                  terug={terug}
                />
              </li>
            );
          })}
        </ul>

        {zonderFiche.length > 0 && (
          <section className="mt-6 rounded-lg border border-amber/50 bg-amber/10 p-4 text-sm">
            <p className="font-medium text-ink">
              Ingeschreven, maar nog zonder fiche
            </p>
            <p className="mt-1 text-xs text-ink-dim">
              Deze kinderen staan nog niet in het ouderportaal. Heeft het gezin
              al een account, zet het kind dan op de lijst: dan kan je het
              aanduiden en vult de ouder de fiche bij het afzetten aan. Zonder
              account zet Kim het kind erop.
            </p>
            <ul className="mt-3 space-y-2">
              {zonderFiche.map((k, i) => (
                <li key={`${k.naam}-${i}`} className="rounded-md bg-surface/70 p-3">
                  <p>
                    <strong className="text-ink">{k.naam}</strong>
                    <span className="text-ink-dim">
                      {k.leeftijd ? ` · ${k.leeftijd}${/jaar/.test(k.leeftijd) ? "" : " jaar"}` : ""}
                      {k.ouder ? ` · ${k.ouder}` : ""}
                      {k.gsm ? ` · ${k.gsm}` : ""}
                    </span>
                  </p>
                  {k.gezinId ? (
                    <form action={zetZonderFicheErop} className="mt-2">
                      <input type="hidden" name="activiteit_id" value={id} />
                      <input type="hidden" name="naam" value={k.naam} />
                      <button
                        type="submit"
                        className="rounded-md border border-forest px-3 py-1 text-xs font-medium text-forest-dark hover:bg-forest/10"
                      >
                        Op de lijst zetten
                      </button>
                    </form>
                  ) : (
                    <p className="mt-1 text-xs text-ink-dim">
                      Nog geen account: Kim zet dit kind erop.
                    </p>
                  )}
                </li>
              ))}
            </ul>
          </section>
        )}
      </main>
    </>
  );
}
