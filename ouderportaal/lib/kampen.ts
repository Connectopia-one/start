import type { Activiteit } from "@/lib/activiteiten";

/*
  Kampdagen samennemen tot één kamp.

  Kim op 9 december 2026: "kan ik in mijn beheerscherm aub ook filteren op
  kampen? En ook per kamp een overzicht pagina maken zodat we 1 blad hebben
  waar duidelijk opstaat welke dagen hoeveel en welke kinderen en leeftijd?"

  Er is geen tabel met kampen: elke dag is een eigen activiteit, met een naam
  zoals "Kerst maandag 21 december" of "Hasselt dinsdag 3 november". Het
  eerste woord zegt welk kamp het is. Dagen met hetzelfde eerste woord die
  dicht bij elkaar liggen, horen samen; ligt er meer dan drie dagen tussen,
  dan begint er een nieuw kamp. Zo worden de kerstdagen van 21 tot 23 en van
  28 tot 30 december twee kampen, en Hasselt en Genk in de herfst ook.

  Enkel activiteiten van de soort "kamp" met een datum doen mee; lessen en
  werkingen blijven daarbuiten.
*/

export type Kamp = {
  /* Zoals in het webadres: kerst-2026-12-21. */
  sleutel: string;
  /* Zoals op het scherm: "Kerst 21 tot 23 december". */
  naam: string;
  dagen: Activiteit[];
  archief: boolean;
};

const MAANDEN = [
  "januari", "februari", "maart", "april", "mei", "juni",
  "juli", "augustus", "september", "oktober", "november", "december",
];

function eersteWoord(naam: string) {
  return naam.trim().split(/\s+/)[0] ?? "";
}

function dagVerschil(a: string, b: string) {
  return Math.round((Date.parse(b) - Date.parse(a)) / 86_400_000);
}

function kampNaam(woord: string, van: string, tot: string) {
  const [, m1, d1] = van.split("-").map(Number);
  const [, m2, d2] = tot.split("-").map(Number);
  if (van === tot) return `${woord} ${d1} ${MAANDEN[m1 - 1]}`;
  if (m1 === m2) return `${woord} ${d1} tot ${d2} ${MAANDEN[m1 - 1]}`;
  return `${woord} ${d1} ${MAANDEN[m1 - 1]} tot ${d2} ${MAANDEN[m2 - 1]}`;
}

export function groepeerKampen(activiteiten: Activiteit[]): Kamp[] {
  const dagen = activiteiten
    .filter((a) => a.soort === "kamp" && a.datum)
    .sort((a, b) => (a.datum ?? "").localeCompare(b.datum ?? ""));

  const perWoord = new Map<string, Activiteit[][]>();
  for (const dag of dagen) {
    const woord = eersteWoord(dag.naam);
    const reeksen = perWoord.get(woord) ?? [];
    const laatste = reeksen[reeksen.length - 1];
    const vorige = laatste?.[laatste.length - 1];
    if (vorige && dagVerschil(vorige.datum!, dag.datum!) <= 3) laatste.push(dag);
    else reeksen.push([dag]);
    perWoord.set(woord, reeksen);
  }

  const kampen: Kamp[] = [];
  for (const [woord, reeksen] of perWoord) {
    for (const reeks of reeksen) {
      const van = reeks[0].datum!;
      const tot = reeks[reeks.length - 1].datum!;
      kampen.push({
        sleutel: `${woord.toLowerCase()}-${van}`,
        naam: kampNaam(woord, van, tot),
        dagen: reeks,
        archief: reeks.every((d) => d.archief),
      });
    }
  }
  return kampen.sort((a, b) =>
    (a.dagen[0].datum ?? "").localeCompare(b.dagen[0].datum ?? ""),
  );
}
