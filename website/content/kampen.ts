/*
  De vakantiekampen waarvoor je online kan inschrijven, op /kampen/inschrijven.

  Kim op 28 oktober 2026: "de inschrijving zoals ze gebeurt via het young
  engineers website is handiger. Kunnen we het ook op die manier bouwen? En het
  wel nog steeds in het beheer laten toekomen van ouderportaal zoals nu?"
  Dus: kaartjes met "Kies dit", één formulier eronder, de prijs rekent mee, en
  elke inschrijving komt in Beheer → Aanvragen terecht. Betalen gebeurt met een
  overschrijving, zoals bij Young Engineers (Kims keuze, 28 oktober 2026).

  EEN KAMP TOEVOEGEN
  Kopieer een blok in de lijst `kampen` en pas het aan. Let op de `naam` van
  elke dag: dat is de naam van de lijst in het ouderportaal (Beheer →
  Lijsten). Gebruik dus altijd dezelfde vorm, "Plaats weekdag dag maand".
  Een kamp waarvan alle dagen voorbij zijn, verdwijnt vanzelf van de pagina.

  VOLZET
  Zet `volzet: true`. Het kaartje blijft staan, maar wie dan inschrijft, komt
  op de wachtlijst en moet nog niets betalen.

  NOG NIET ZEKER
  Zet `bevestigen: true` voor een kamp dat pas doorgaat als er genoeg
  inschrijvingen zijn. Ouders schrijven in, maar betalen pas als jij het kamp
  bevestigt.
*/

export const kampRegels = {
  prijsPerDag: 40,
  /* Korting per dag voor elk volgend kind uit hetzelfde gezin, zoals bij
     Young Engineers. Zet op 0 om ze weg te laten. */
  broerZusKorting: 5,
  uren: "Elke dag van 9u tot 15u",
  leeftijd: "6 tot 15 jaar",
  rekening: "BE61 0689 6047 3617",
  rekeninghouder: "Connectopia vzw",
  /* Hetzelfde onderwerp als het oude inschrijfformulier, zodat oude en nieuwe
     inschrijvingen in het ouderportaal samen gefilterd worden. */
  onderwerp: "Inschrijving via de website — Vakantiekampen",
  /* Wanneer een ouder betaalt; staat op de bedanktpagina na "Schrijf €… over,".
     Kim op 3 november 2026: liefst meteen, zoals in de kampvoorwaarden. */
  betaaltermijn: "liefst meteen",
};

export type KampDag = {
  /* De naam van de lijst in het ouderportaal. */
  naam: string;
  /* Zoals de ouder het leest. */
  label: string;
  /* jjjj-mm-dd, om voorbije dagen weg te laten. */
  datum: string;
};

export type Kamp = {
  id: string;
  titel: string;
  thema: string;
  plaats: "Hasselt" | "Genk";
  adres: string;
  wanneer: string;
  foto: string;
  fotoBeschrijving: string;
  dagen: KampDag[];
  volzet?: boolean;
  bevestigen?: boolean;
  opmerking?: string;
};

export const kampen: Kamp[] = [
  {
    id: "herfst-hasselt",
    titel: "Herfstkamp Hasselt",
    thema: "Young Engineer Held",
    plaats: "Hasselt",
    adres: "Level X 28, Vilderstraat 28, Hasselt",
    wanneer: "Maandag 2 en dinsdag 3 november 2026",
    foto: "young-engineers.jpg",
    fotoBeschrijving: "Kinderen bouwen samen met lego en techniek.",
    dagen: [
      { naam: "Hasselt maandag 2 november", label: "Maandag 2 november", datum: "2026-11-02" },
      { naam: "Hasselt dinsdag 3 november", label: "Dinsdag 3 november", datum: "2026-11-03" },
    ],
  },
  {
    id: "herfst-genk",
    titel: "Herfstkamp Genk",
    thema: "Creatieve duizendpoot: van techniek tot design",
    plaats: "Genk",
    adres: "T2 Campus, Thor Park 8040, Genk",
    wanneer: "Woensdag 4 en donderdag 5 november 2026",
    foto: "vakantiekampen.jpg",
    fotoBeschrijving:
      "Een kind drukt op een knop bij een proefopstelling met een gele onderzeeër in een waterbak.",
    dagen: [
      { naam: "Genk woensdag 4 november", label: "Woensdag 4 november", datum: "2026-11-04" },
      { naam: "Genk donderdag 5 november", label: "Donderdag 5 november", datum: "2026-11-05" },
    ],
  },
  {
    id: "kerst-hasselt",
    titel: "Kerstkamp Hasselt (week 1)",
    thema: "Kies zelf je dagen",
    plaats: "Hasselt",
    adres: "Vilderstraat 28, Hasselt",
    wanneer: "Maandag 21 tot woensdag 23 december 2026",
    foto: "vakantiekampen.jpg",
    fotoBeschrijving:
      "Een kind drukt op een knop bij een proefopstelling met een gele onderzeeër in een waterbak.",
    dagen: [
      { naam: "Kerst maandag 21 december", label: "Maandag 21 december", datum: "2026-12-21" },
      { naam: "Kerst dinsdag 22 december", label: "Dinsdag 22 december", datum: "2026-12-22" },
      { naam: "Kerst woensdag 23 december", label: "Woensdag 23 december", datum: "2026-12-23" },
    ],
  },
  {
    id: "kerst-hasselt-week-2",
    titel: "Kerstkamp Hasselt (week 2)",
    thema: "Kies zelf je dagen",
    plaats: "Hasselt",
    adres: "Vilderstraat 28, Hasselt",
    wanneer: "Maandag 28 tot woensdag 30 december 2026",
    foto: "young-engineers.jpg",
    fotoBeschrijving: "Kinderen bouwen samen met lego en techniek.",
    volzet: true,
    dagen: [
      { naam: "Kerst maandag 28 december", label: "Maandag 28 december", datum: "2026-12-28" },
      { naam: "Kerst dinsdag 29 december", label: "Dinsdag 29 december", datum: "2026-12-29" },
      { naam: "Kerst woensdag 30 december", label: "Woensdag 30 december", datum: "2026-12-30" },
    ],
  },
  {
    id: "krokus-hasselt",
    titel: "Krokuskamp Hasselt",
    thema: "Bouwen, uitvinden en samen ontdekken",
    plaats: "Hasselt",
    adres: "Level X 28, Vilderstraat 28, Hasselt",
    wanneer: "8 tot 10 februari en 11 en 12 februari 2027",
    foto: "kampen-samen-knutselen.jpg",
    fotoBeschrijving: "Twee kinderen tonen trots de kleurrijke vossen die ze zelf maakten.",
    bevestigen: true,
    opmerking:
      "Dit kamp gaat door als er genoeg inschrijvingen zijn. Je betaalt pas als we het bevestigen.",
    dagen: [
      { naam: "Krokus Hasselt maandag 8 februari", label: "Maandag 8 februari", datum: "2027-02-08" },
      { naam: "Krokus Hasselt dinsdag 9 februari", label: "Dinsdag 9 februari", datum: "2027-02-09" },
      { naam: "Krokus Hasselt woensdag 10 februari", label: "Woensdag 10 februari", datum: "2027-02-10" },
      { naam: "Krokus Hasselt donderdag 11 februari", label: "Donderdag 11 februari", datum: "2027-02-11" },
      { naam: "Krokus Hasselt vrijdag 12 februari", label: "Vrijdag 12 februari", datum: "2027-02-12" },
    ],
  },
  {
    id: "krokus-genk",
    titel: "Krokuskamp Genk",
    thema: "Bouwen, uitvinden en samen ontdekken",
    plaats: "Genk",
    adres: "T2 Campus, Thor Park 8040, Genk",
    wanneer: "8 tot 10 februari en 11 en 12 februari 2027",
    foto: "kampen-samen-dozen.jpg",
    fotoBeschrijving: "Twee kinderen duwen samen een kar vol dozen.",
    bevestigen: true,
    opmerking:
      "Dit kamp gaat door als er genoeg inschrijvingen zijn. Je betaalt pas als we het bevestigen.",
    dagen: [
      { naam: "Krokus Genk maandag 8 februari", label: "Maandag 8 februari", datum: "2027-02-08" },
      { naam: "Krokus Genk dinsdag 9 februari", label: "Dinsdag 9 februari", datum: "2027-02-09" },
      { naam: "Krokus Genk woensdag 10 februari", label: "Woensdag 10 februari", datum: "2027-02-10" },
      { naam: "Krokus Genk donderdag 11 februari", label: "Donderdag 11 februari", datum: "2027-02-11" },
      { naam: "Krokus Genk vrijdag 12 februari", label: "Vrijdag 12 februari", datum: "2027-02-12" },
    ],
  },
  {
    id: "pasen-hasselt",
    titel: "Paaskamp Hasselt",
    thema: "Bouwen, uitvinden en samen ontdekken",
    plaats: "Hasselt",
    adres: "Level X 28, Vilderstraat 28, Hasselt",
    wanneer: "30 en 31 maart en 1 en 2 april 2027",
    foto: "kampen-samen-bouwen.jpg",
    fotoBeschrijving: "Kinderen bouwen samen aan tafel met een kleurrijke bouwset.",
    bevestigen: true,
    opmerking:
      "Dit kamp gaat door als er genoeg inschrijvingen zijn. Je betaalt pas als we het bevestigen.",
    dagen: [
      { naam: "Pasen Hasselt dinsdag 30 maart", label: "Dinsdag 30 maart", datum: "2027-03-30" },
      { naam: "Pasen Hasselt woensdag 31 maart", label: "Woensdag 31 maart", datum: "2027-03-31" },
      { naam: "Pasen Hasselt donderdag 1 april", label: "Donderdag 1 april", datum: "2027-04-01" },
      { naam: "Pasen Hasselt vrijdag 2 april", label: "Vrijdag 2 april", datum: "2027-04-02" },
    ],
  },
  {
    id: "pasen-genk",
    titel: "Paaskamp Genk",
    thema: "Bouwen, uitvinden en samen ontdekken",
    plaats: "Genk",
    adres: "T2 Campus, Thor Park 8040, Genk",
    wanneer: "5 en 6 april en 7 en 8 april 2027",
    foto: "kampen-samen-doos.jpg",
    fotoBeschrijving: "Kinderen werken samen aan een grote kartonnen doos.",
    bevestigen: true,
    opmerking:
      "Dit kamp gaat door als er genoeg inschrijvingen zijn. Je betaalt pas als we het bevestigen.",
    dagen: [
      { naam: "Pasen Genk maandag 5 april", label: "Maandag 5 april", datum: "2027-04-05" },
      { naam: "Pasen Genk dinsdag 6 april", label: "Dinsdag 6 april", datum: "2027-04-06" },
      { naam: "Pasen Genk woensdag 7 april", label: "Woensdag 7 april", datum: "2027-04-07" },
      { naam: "Pasen Genk donderdag 8 april", label: "Donderdag 8 april", datum: "2027-04-08" },
    ],
  },
];
