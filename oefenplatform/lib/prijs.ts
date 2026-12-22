/*
  De prijs van het oefenplatform staat hier, en alleen hier.
  Pas je hem hier aan, dan verandert hij meteen op elke pagina en bij de betaling.

  Gewone prijs: €50 per schooljaar, voor het hele gezin.

  Kerst- en nieuwjaarsactie (Kim, 22 december 2026): van woensdag 23 december
  2026 tot en met zaterdag 2 januari 2027 kost een schooljaar €40. Daarvoor en
  daarna geldt vanzelf weer €50, zonder dat er iets opnieuw gezet moet worden.
  De datum telt in Belgische tijd (om middernacht).

  (Eerder liep hier de Black Friday-actie, tot en met 27 november 2026 €20.)

  PRIJS_ACTIE_EUR     = de actieprijs (van ACTIE_EERSTE_DAG tot en met ACTIE_LAATSTE_DAG)
  PRIJS_STRAKS_EUR    = de gewone prijs
  ACTIE_EERSTE_DAG    = de eerste dag aan de actieprijs, als jjjj-mm-dd
  ACTIE_LAATSTE_DAG   = de laatste dag aan de actieprijs, als jjjj-mm-dd

  Wil je de actie langer laten lopen? Schuif dan ACTIE_LAATSTE_DAG op en pas de
  datum in de teksten hieronder mee aan. Houd ook website/content/oefenplatform.ts
  gelijk.
*/

import { schooljaarEindeLabel } from "@/lib/schooljaar";

export const PRIJS_ACTIE_EUR = 40;
export const PRIJS_STRAKS_EUR = 50;
export const ACTIE_EERSTE_DAG = "2026-12-23";
export const ACTIE_LAATSTE_DAG = "2027-01-02";

/* De datum van vandaag in België, als jjjj-mm-dd. */
function vandaagInBelgie(): string {
  return new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Brussels" }).format(new Date());
}

/* Loopt de actie vandaag? Van 23 december 2026 tot en met 2 januari 2027. */
export function actieLoopt(): boolean {
  const vandaag = vandaagInBelgie();
  return vandaag >= ACTIE_EERSTE_DAG && vandaag <= ACTIE_LAATSTE_DAG;
}

/* Wat een gezin vandaag betaalt voor een volledig schooljaar. */
export function prijsNu(): number {
  return actieLoopt() ? PRIJS_ACTIE_EUR : PRIJS_STRAKS_EUR;
}

/*
  Wat dit gezin betaalt. Betalers die de enquête en een review instuurden,
  houden als dank hun vaste prijs (20 euro) zolang ze lid blijven, ook als de
  gewone prijs stijgt (Kim, 5 november 2026). Is de gewone prijs ooit lager,
  dan betalen ze die.
*/
export function prijsVoor(profile: { vaste_prijs_eur?: number | null } | null | undefined): number {
  const vast = profile?.vaste_prijs_eur;
  return vast && vast > 0 ? Math.min(vast, prijsNu()) : prijsNu();
}

/** Heeft dit gezin een vaste prijs die lager is dan de gewone? */
export function heeftVastePrijs(profile: { vaste_prijs_eur?: number | null } | null | undefined): boolean {
  return prijsVoor(profile) < prijsNu();
}

/*
  Het zinnetje dat bij de prijs hoort zolang de actie loopt. Na de laatste dag
  verdwijnt het overal vanzelf.
*/
export function tijdelijkePrijsUitleg(): string {
  return (
    `Kerst- en nieuwjaarscadeau: van 23 december tot en met 2 januari betaal je €${PRIJS_ACTIE_EUR} in plaats van €${PRIJS_STRAKS_EUR} ` +
    `voor een volledig schooljaar, voor het hele gezin. ` +
    `Wie nu betaalt, heeft toegang van nu tot en met ${schooljaarEindeLabel()}.`
  );
}

/* Korte versie, voor waar weinig plaats is. */
export function tijdelijkePrijsKort(): string {
  return `kerstactie tot en met 2 januari, daarna €${PRIJS_STRAKS_EUR}`;
}
