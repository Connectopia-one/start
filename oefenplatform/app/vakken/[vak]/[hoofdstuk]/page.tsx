import Link from "next/link";
import { notFound } from "next/navigation";
import { Header } from "@/components/Header";
import { Quiz } from "@/components/Quiz";
import { getSessionProfile } from "@/lib/auth";
import { hoofdstukToegankelijk } from "@/lib/toegang";
import { createClient } from "@/lib/supabase/server";
import {
  prijsNu,
  actieLoopt,
  tijdelijkePrijsKort,
} from "@/lib/prijs";
import { schooljaarEindeLabel } from "@/lib/schooljaar";
import { vindNiveau } from "@/lib/niveaus";
import { isTaalvak } from "@/lib/taalvak";
import { maakVraag } from "@/lib/vraagrij";
import { HoofdstukTabs } from "@/components/HoofdstukTabs";
import { GeoGebraCalculator } from "@/components/GeoGebraCalculator";
import { Leerbundel, type LeerbundelBlok } from "@/components/Leerbundel";
import { Leestekst, type Woord } from "@/components/Leestekst";
import { Prent } from "@/components/Prent";
import { vindPrent } from "@/lib/prent";
import { Bijlagen } from "@/components/Bijlagen";
import { vindBijlagen } from "@/inhoud/bijlagen";
import { Leidraad } from "@/components/Leidraad";
import { MeldingKnop } from "@/components/MeldingKnop";
import { TerugNaarVak } from "@/components/TerugNaarVak";
import { heeftKlikbareBundel } from "@/lib/leerbundel";
import { leertVoorDg } from "@/lib/leerrichting";
import { hoofdstukblad } from "@/inhoud/inEenBlik";

export default async function HoofdstukPage({
  params,
}: {
  params: Promise<{ vak: string; hoofdstuk: string }>;
}) {
  const { vak: vakSlug, hoofdstuk: volgnummerStr } = await params;
  const volgnummer = Number(volgnummerStr);

  const session = await getSessionProfile();
  const supabase = await createClient();

  const { data: vak } = await supabase
    .from("vakken")
    .select("id, naam, slug, rekenmachine")
    .eq("slug", vakSlug)
    .single();
  if (!vak) notFound();

  const { data: hoofdstuk } = await supabase
    .from("hoofdstukken")
    .select("id, titel, volgnummer, gratis, niveau, leestekst, woordenlijst")
    .eq("vak_id", vak.id)
    .eq("volgnummer", volgnummer)
    .single();
  if (!hoofdstuk) notFound();

  const niveau = vindNiveau(hoofdstuk.niveau);
  const blik = niveau ? hoofdstukblad(niveau.slug, vak.slug, hoofdstuk.titel) : null;

  // Een hoofdstuk waarin je beschrijft wat je ziet, hangt zijn prent aan
  // zijn titel; zie lib/prent.ts. Staat er geen, dan is er niets te zien.
  const prent = vindPrent(vak.slug, hoofdstuk.titel);
  // De bijlagen van de Examencommissie bij dit vak, zie inhoud/bijlagen.ts.
  const bijlagen = vindBijlagen(hoofdstuk.niveau, vak.slug);

  const magVolledig = hoofdstukToegankelijk(
    hoofdstuk.gratis,
    session?.profile ?? null,
  );

  const { data: vragenRuw } = magVolledig
    ? await supabase
        .from("vragen")
        // "*" en niet de kolommen apart: zolang spellingvarianten.sql nog niet
        // gedraaid is, bestaat "varianten" nog niet, en een select op die naam
        // zou dan het hele hoofdstuk leeg laten.
        .select("*")
        .eq("hoofdstuk_id", hoofdstuk.id)
        .order("volgnummer", { ascending: true })
    : { data: [] };

  // Bedrijfs- of welzijnswetenschappen gekozen (lib/leerrichting.ts)? Dan
  // vallen de vragen weg die zij niet nodig hebben.
  const dg = await leertVoorDg();
  const alleRijen = vragenRuw ?? [];
  const rijen = dg ? alleRijen.filter((r) => r.niet_voor_dg !== true) : alleRijen;
  const dgWeg = alleRijen.length - rijen.length;

  const vragen = await Promise.all(
    rijen.map((rij) => maakVraag(supabase, rij)),
  );

  const { data: kinderen } = session
    ? await supabase
        .from("kinderen")
        // "*" en niet de kolommen apart: zolang voortgangsbalk.sql nog niet
        // gedraaid is, bestaat toon_voortgang nog niet en zou een select op
        // die naam een fout geven. Dan zou het platform helemaal geen kinderen
        // meer zien, en dus ook geen voortgang meer bijhouden.
        .select("*")
        .eq("profile_id", session.userId)
        .order("naam")
    : { data: [] };

  const { data: leerstofRijen } = magVolledig
    ? await supabase
        .from("leerstof")
        .select("id, titel, bestandspad")
        .eq("hoofdstuk_id", hoofdstuk.id)
        .order("created_at", { ascending: false })
    : { data: [] };

  const { data: bundelRijen } = magVolledig
    ? await supabase
        .from("leerbundel")
        .select("id, soort, tekst, afbeelding_pad")
        .eq("hoofdstuk_id", hoofdstuk.id)
        .order("volgnummer", { ascending: true })
    : { data: [] };

  const bundel: LeerbundelBlok[] = await Promise.all(
    (bundelRijen ?? []).map(async (b) => {
      if (!b.afbeelding_pad) {
        return {
          id: b.id,
          soort: b.soort,
          tekst: b.tekst,
          afbeeldingUrl: null,
        };
      }
      const { data } = await supabase.storage
        .from("leerbundel")
        .createSignedUrl(b.afbeelding_pad, 3600);
      return {
        id: b.id,
        soort: b.soort,
        tekst: b.tekst,
        afbeeldingUrl: data?.signedUrl ?? null,
      };
    }),
  );

  // De interactieve leerbundel staat op een eigen bladzijde; hier hangt
  // alleen de knop ernaartoe. Zie app/vakken/[vak]/[hoofdstuk]/leerbundel.
  const tocht =
    magVolledig &&
    heeftKlikbareBundel(vak.slug, hoofdstuk.titel, hoofdstuk.niveau);

  /* Een ouder meldde op 9 oktober 2026 dat de oefenbundel boven de leerstof
     stond. De lijst ging op de datum van opladen, en de oefenbundels zijn er
     later bij gekomen dan de leerbundels, dus kwamen ze bovenaan. Dat leest
     averechts: je leest eerst en oefent daarna. De oefenbundel zakt nu altijd
     naar onder, hoe laat hij ook opgeladen is. */
  const isOefenbundel = (titel: string) =>
    titel.trim().toLowerCase().startsWith("oefenbundel");

  /* "… — deel 1" of "… — deel 2" in de titel: dan is dit de helft van een
     thema en deelt het zijn leerstof met de andere helft. */
  const deelVan = /^(.+?) — deel [12]$/.exec(hoofdstuk.titel)?.[1] ?? null;

  const leerstof = await Promise.all(
    [...(leerstofRijen ?? [])]
      .sort(
        (a, b) =>
          Number(isOefenbundel(a.titel)) - Number(isOefenbundel(b.titel)),
      )
      .map(async (l) => {
        const { data } = await supabase.storage
          .from("leerstof")
          .createSignedUrl(l.bestandspad, 3600);
        return { id: l.id, titel: l.titel, url: data?.signedUrl ?? null };
      }),
  );

  return (
    <>
      <Header naam={session?.profile?.full_name} rol={session?.profile?.role} />
      <main className="mx-auto w-full max-w-2xl flex-1 px-6 py-10">
        {/* Terug naar de hoofdstukken van dit vak, niet naar het hele niveau:
            daar kwam het kind net vandaan. */}
        <Link
          href={niveau ? `/niveaus/${niveau.slug}/${vak.slug}` : "/"}
          className="inline-flex items-center gap-1.5 rounded-full border border-border bg-surface px-3.5 py-1.5 text-sm text-ink-dim transition hover:border-forest hover:text-ink"
        >
          &larr;{" "}
          {niveau
            ? `${vak.naam} in ${niveau.emoji} ${niveau.naam}`
            : "Categorieën"}
        </Link>
        <h1 className="mt-2 font-display text-2xl font-semibold text-ink">
          {vak.naam} — {hoofdstuk.titel}
        </h1>

        {/* Een ouder meldde op 9 oktober 2026 "Pythagoras deel 1 en 2 zijn
            hetzelfde". Dat klopt voor de leerstof en niet voor de vragen: een
            thema wordt bij ons twee hoofdstukken van twintig vragen, met
            dezelfde leerbundel eronder. Wie dat niet weet, denkt dat hij
            tweemaal hetzelfde hoofdstuk voor zich heeft. */}
        {deelVan && (
          <p className="mt-1 text-sm text-ink-dim">
            Deel 1 en deel 2 van {deelVan} gaan over dezelfde leerstof. Alleen
            de vragen zijn andere.
          </p>
        )}

        {tocht && (
          <Link
            href={`/vakken/${vak.slug}/${hoofdstuk.volgnummer}/leerbundel`}
            className="mt-4 flex items-center justify-between gap-3 rounded-xl border border-forest/40 bg-forest/5 px-5 py-4 transition hover:border-forest"
          >
            <span>
              <span className="block font-display text-base font-semibold text-ink">
                🥾 De tocht door dit hoofdstuk
              </span>
              <span className="mt-0.5 block text-sm text-ink-dim">
                De leerstof als haltes, met stempels
                {hoofdstuk.niveau === "start" ? " en een spelletje" : ""} op het
                einde.
              </span>
            </span>
            <span className="shrink-0 text-forest-dark">&rarr;</span>
          </Link>
        )}

        {!magVolledig ? (
          <div className="mt-8 rounded-xl border border-amber/40 bg-amber/10 px-5 py-6 text-sm text-ink">
            <p className="font-medium">Dit hoofdstuk is nog op slot.</p>
            <p className="mt-2 text-ink-dim">
              Geef volledige toegang tot alle hoofdstukken vrij voor €
              {prijsNu()} per schooljaar
              {actieLoopt() && <> ({tijdelijkePrijsKort()})</>} (geldig tot
              en met {schooljaarEindeLabel()}), of vraag als plusklas-gezin de
              gratis toegangscode aan.
            </p>
            <Link
              href={session ? "/betalen" : "/registreren"}
              className="mt-4 inline-block rounded-md bg-forest px-4 py-2 text-sm font-medium text-white transition hover:bg-forest-dark"
            >
              {session ? "Toegang vrijgeven" : "Account maken"}
            </Link>
          </div>
        ) : (
          <HoofdstukTabs
            aantalLeerstof={leerstof.length + (bundel.length ? 1 : 0) + (blik ? 1 : 0)}
            oefeningen={
              <>
                {/* Beschrijven wat je ziet: de prent blijft boven de vragen
                    staan, net als de leestekst hieronder. */}
                {prent && (
                  <div className="mb-6">
                    <Prent prent={prent} />
                  </div>
                )}
                {/* Begrijpend lezen: de tekst blijft boven de vragen staan. */}
                {hoofdstuk.leestekst && (
                  <div className="mb-6">
                    <Leestekst
                      tekst={hoofdstuk.leestekst}
                      woorden={(hoofdstuk.woordenlijst as Woord[] | null) ?? []}
                    />
                  </div>
                )}
                {/* Bijlagen zoals op het examen: klap open wat je nodig hebt. */}
                {bijlagen && (
                  <div className="mb-6">
                    <Bijlagen set={bijlagen} />
                  </div>
                )}
                {dgWeg > 0 && (
                  <p className="mb-4 rounded-xl border border-orange-300 bg-orange-50 px-4 py-3 text-sm text-ink">
                    <span aria-hidden>🟠</span>{" "}
                    {vragen.length === 0
                      ? "Je leert voor bedrijfs- of welzijnswetenschappen. Dit hoofdstuk heb je niet nodig."
                      : `Je leert voor bedrijfs- of welzijnswetenschappen. ${dgWeg} ${dgWeg === 1 ? "vraag" : "vragen"} over leerstof die je niet nodig hebt, ${dgWeg === 1 ? "staat" : "staan"} er niet bij.`}{" "}
                    Dat kies je bovenaan het vak.
                  </p>
                )}
                {vragen.length > 0 && (
                <Quiz
                  vragen={vragen}
                  kinderen={(kinderen ?? []).map((k) => ({
                    id: k.id,
                    naam: k.naam,
                    toonVoortgang: Boolean(k.toon_voortgang),
                    toonKleuren: Boolean(k.toon_kleuren),
                    toonVoorlezen: Boolean(k.toon_voorlezen),
                    toonFiguurtjes: Boolean(k.toon_figuurtjes),
                  }))}
                  hoofdstukId={hoofdstuk.id}
                  taalvak={isTaalvak(vak.slug)}
                  altijdVoorlezen={hoofdstuk.niveau === "ready" || hoofdstuk.niveau === "launchpad"}
                />
                )}
              </>
            }
            rekenmachine={vak.rekenmachine ? <GeoGebraCalculator /> : null}
            leerstof={
              <>
                {/* Alles in één blik: de leerstof op één blad (Kim, 30
                    november 2026). Zie inhoud/inEenBlik.ts. */}
                {blik && (
                  <div className="mb-6 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-forest/40 bg-forest/5 px-5 py-4">
                    <a
                      href={blik.bekijken}
                      target="_blank"
                      rel="noopener"
                      className="group"
                    >
                      <span className="block font-display text-base font-semibold text-ink group-hover:text-forest-dark">
                        🖼️ Alles in één blik
                      </span>
                      <span className="mt-0.5 block text-sm text-ink-dim">
                        De leerstof op één blad, met een tekening waar het kan.
                      </span>
                    </a>
                    <span className="flex gap-2 text-sm">
                      <a
                        href={blik.bekijken}
                        target="_blank"
                        rel="noopener"
                        className="rounded-full border border-border bg-surface px-3 py-1 text-forest-dark transition hover:border-forest"
                      >
                        Bekijken
                      </a>
                      <a
                        href={blik.afdrukken}
                        target="_blank"
                        rel="noopener"
                        className="rounded-full border border-border bg-surface px-3 py-1 text-forest-dark transition hover:border-forest"
                      >
                        Afdrukken (pdf)
                      </a>
                    </span>
                  </div>
                )}
                <Leerbundel blokken={bundel} />
                <div className="mt-6 space-y-2">
                  {leerstof.map((l) =>
                    l.url ? (
                      <a
                        key={l.id}
                        href={l.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="flex items-center justify-between rounded-lg border border-border bg-surface px-4 py-3 text-sm hover:border-forest"
                      >
                        <span className="text-ink">📄 {l.titel}</span>
                        <span className="text-forest-dark">Openen &rarr;</span>
                      </a>
                    ) : null,
                  )}
                  {!leerstof.length && !bundel.length && (
                    <p className="text-sm text-ink-dim">
                      Er is nog geen leerstof voor dit hoofdstuk.
                    </p>
                  )}
                </div>
              </>
            }
          />
        )}

        {/* Feedback komt binnen bij het hoofdstuk zelf, en bij de vraag als
            ze die aanduiden. Zo weet je meteen waar je moet ingrijpen. */}
        <MeldingKnop
          hoofdstukId={hoofdstuk.id}
          vragen={vragen.map((v) => ({
            id: v.id,
            volgnummer: v.volgnummer,
            vraag: v.vraag,
          }))}
        />

        <Leidraad />

        <TerugNaarVak
          href={niveau ? `/niveaus/${niveau.slug}/${vak.slug}` : "/"}
          label={
            niveau
              ? `${vak.naam} in ${niveau.emoji} ${niveau.naam}`
              : "de categorieën"
          }
        />
      </main>
    </>
  );
}
