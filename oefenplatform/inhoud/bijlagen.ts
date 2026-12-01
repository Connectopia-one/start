/*
  Bijlagen van de Examencommissie, boven de vragen.

  Kim, 30 november 2026: bij een vraag als "Welk middel uit bijlage 2?" moet
  een kind die bijlage ook kunnen openslaan, zoals het op het examen met zijn
  hulpmiddelen werkt. Daarom staat bij de vakken hieronder een kadertje dat je
  openklapt, boven de vragen van elk hoofdstuk en bij het examen per vak.

  De inhoud is overgenomen uit de bijlagen van de vakfiche van de
  Examencommissie secundair onderwijs (Vlaamse overheid), met de bron eronder.
  Wat de vakfiche zelf "dit krijg je niet tijdens het examen" noemt, zoals de
  begrippen en notaties bij statistiek of de bijlagen bij filosofie en recht,
  staat hier bewust niet: dat moet een kind kennen, en de vragen daarover
  zouden anders niets meer toetsen.

  Het kadertje hangt aan het vak en het niveau, niet aan de databank: er hoeft
  dus geen SQL voor gedraaid te worden. Zie vindBijlagen hieronder.

  Formules schrijf je zoals overal: tussen \( en \) (zie lib/wiskunde.ts).
*/

export type BijlageBlok =
  | { soort: "p"; tekst: string }
  | { soort: "lijst"; items: string[] }
  | { soort: "tabel"; kop?: string[]; rijen: string[][] };

export type Bijlage = { titel: string; blokken: BijlageBlok[] };

export type BijlagenSet = {
  /** Kop van het kadertje. */
  titel: string;
  /** Eén zin onder de kop. */
  onder: string;
  bijlagen: Bijlage[];
  bron: string;
};

// eslint-disable-next-line @typescript-eslint/no-unused-vars
const KF_BOOST: BijlagenSet = {
  titel: "Bijlagen bij dit vak",
  onder:
    "De vier bijlagen van de Examencommissie. Open ze als een vraag ernaar verwijst, of als je een woord voor je analyse zoekt.",
  bron:
    "Bron: bijlagen 1 tot 4 van de vakfiche Kunstbeschouwing en filosofie, 2de graad doorstroom (2027), Examencommissie secundair onderwijs, Vlaamse overheid.",
  bijlagen: [
    {
      titel: "Bijlage 1. Middelen voor vormgeving bij beeldende kunst",
      blokken: [
        {
          soort: "tabel",
          kop: ["", "", "", ""],
          rijen: [
            ["Bouwstenen", "vorm", "", "hoekig / rond / vierkant / kegel / hol / bol / tweedimensionaal / driedimensionaal"],
            ["", "compositie", "compositiegrondvorm", "horizontaal / verticaal / diagonaal / driehoek"],
            ["", "", "symmetrie", "symmetrisch / asymmetrisch / verspreid / overall / centraal"],
            ["", "kleur", "kleuren", "primair / secundair / tertiair"],
            ["", "", "kleurgebruik", "cerebraal / impressief / expressief / symbolisch"],
            ["", "", "kleurcontrast", "licht-donker / warm-koud / complementair"],
            ["", "licht", "lichtcontrast", "klein / groot – zacht / hard – licht / donker"],
            ["", "", "schaduw", "eigen schaduw / slagschaduw"],
            ["", "ruimte", "dimensie", "hoogte / breedte / diepte"],
            ["", "", "perspectief", "lijn-, kikvors-, vogelperspectief"],
            ["Materiaal", "", "schilderkunst", "fresco / olieverf / collage / assemblage"],
            ["", "", "beeldhouwkunst", "steen / klei / brons / hout / ivoor / moderne materialen"],
            ["Technieken", "tweedimensionaal", "schilderkunst", "fresco / olieverf / collage / assemblage"],
            ["", "", "fotografie", "fotomontage / still"],
            ["", "", "grafisch", "collage / assemblage / affiche"],
            ["", "driedimensionaal", "", "hakken / boetseren / construeren / las- en kleeftechnieken"],
          ],
        },
      ],
    },
    {
      titel: "Bijlage 2. Middelen voor vormgeving bij architectuur",
      blokken: [
        {
          soort: "tabel",
          kop: ["", "", "", ""],
          rijen: [
            ["Bouwstenen", "vorm", "", "hoekig / rond / vierkant / kegel / hol / bol / tweedimensionaal / driedimensionaal"],
            ["", "compositie", "compositiegrondvorm", "centraalbouw (cirkel) / langsbouw (langwerpig)"],
            ["", "", "symmetrie", "symmetrisch / asymmetrisch / statisch / dynamisch"],
            ["", "kleur", "kleurgebruik", "monochroom / polychroom"],
            ["", "", "kleurcontrast", "licht-donker / warm-koud / complementair"],
            ["", "licht", "licht", "natuurlijk licht / lichtinval / reflectie"],
            ["", "", "donker", "schaduw / contrast"],
            ["", "ruimte", "binnen – buiten", "open / gesloten / omsloten"],
            ["", "", "dimensie", "hoogte / breedte / diepte"],
            ["Materiaal", "", "", "natuurlijke (natuursteen, hout, …) en niet-natuurlijke materialen (baksteen, beton, glas, staal, …)"],
            ["Technieken", "constructie", "", "dragende constructie / hangende constructie / skeletbouw"],
            ["", "structuur / textuur", "", "opengewerkt / grof / ruw / gepolijst"],
          ],
        },
      ],
    },
    {
      titel: "Bijlage 3. AUB-methode",
      blokken: [
        { soort: "p", tekst: "Om een argument goed uit te leggen, zet je drie stappen, samengevat als AUB." },
        {
          soort: "tabel",
          kop: ["Stap", "Wat doe je?", "Hoe kun je beginnen?"],
          rijen: [
            ["A – Argument", "Noem je argument.", "Mijn argument is dat …"],
            [
              "U – Uitleg",
              "Leg je argument verder uit. Dat kan je doen door twee stappen te volgen: 1. Leg uit waarom het zo is. 2. Leg uit waarom dit goed of slecht is.",
              "want / omdat … · Dit is goed / slecht, want …",
            ],
            [
              "B – Bijvoorbeeld",
              "Bedenk zelf een voorbeeld dat het argument duidelijk maakt. Gebruik daarvoor je eigen fantasie of zoek informatie op het internet.",
              "Stel je voor … of Het is onderzocht dat …",
            ],
          ],
        },
        { soort: "p", tekst: "Een voorbeeld:" },
        {
          soort: "tabel",
          rijen: [
            ["A – Argument", "Mijn argument is dat geen vlees eten beter is voor het milieu."],
            ["U – Uitleg", "1. Door geen vlees te eten draag ik bij tot het verminderen van de veestapel. 2. Minder vleesproductie leidt tot minder CO2-uitstoot."],
            ["B – Bijvoorbeeld", "Volgens de Verenigde Naties zijn de vleesproductie en de veehouderij verantwoordelijk voor 14,5% van de CO2-uitstoot."],
          ],
        },
      ],
    },
    {
      titel: "Bijlage 4. Stappenplan: filosofische teksten analyseren",
      blokken: [
        { soort: "p", tekst: "Stap 1: globaal en oriënterend lezen. Lees de tekst in zijn geheel. Probeer een zicht te krijgen op de structuur ervan. Die heb je nodig om de redenering van de auteur te begrijpen. Let daarbij op:" },
        {
          soort: "lijst",
          items: [
            "de indeling in hoofdstukken, paragrafen en alinea's",
            "structurerende woorden en signaalwoorden",
            "kernbegrippen die meerdere keren voorkomen",
          ],
        },
        { soort: "p", tekst: "Duid in elke alinea een kernzin aan." },
        { soort: "p", tekst: "Stap 2: grondig lezen. Herlees de tekst zorgvuldig. Je moet nadien met eigen woorden aan een vriend kunnen uitleggen hoe een auteur zijn stelling verdedigt. Dit kan je helpen:" },
        {
          soort: "lijst",
          items: [
            "Zoek onbekende woorden en uitdrukkingen op.",
            "Ontleed moeilijke zinnen.",
            "Noteer vragen als je iets niet begrijpt en probeer er antwoorden op te vinden.",
            "Probeer verbanden te zien tussen delen van de tekst en duid ze aan, zoals opsommingen, voorbeelden, de stelling en de argumenten.",
          ],
        },
        { soort: "p", tekst: "Maak een samenvatting in enkele zinnen." },
        { soort: "p", tekst: "Stap 3: reflectie. Na een grondige lezing is het tijd om na te denken over wat je er zelf van denkt. Je kan jezelf deze vragen stellen:" },
        {
          soort: "lijst",
          items: [
            "Welke tegenvoorbeelden kan ik vinden voor de stellingen en de conclusies?",
            "Wat zit me (eventueel) dwars bij wat de auteur schrijft? Welke kritiek heb ik?",
            "Hoe zou de auteur mijn kritiek beantwoorden?",
            "Is er een meningsverschil tussen wat ik denk en wat de auteur schrijft? Als dat zo is, pas dan je eigen overtuiging aan?",
          ],
        },
      ],
    },
  ],
};

const STATISTIEK_BEYOND: BijlagenSet = {
  titel: "Formularium",
  onder: "Dit formularium krijg je ook op het examen. Open het wanneer je een formule nodig hebt.",
  bron:
    "Bron: bijlage Formularium van de vakfiche Statistiek, 3de graad doorstroom (2027), Examencommissie secundair onderwijs, Vlaamse overheid.",
  bijlagen: [
    {
      titel: "Vuistregels voor het interpreteren van de correlatiecoëfficiënt",
      blokken: [
        { soort: "p", tekst: "Voor de correlatiecoëfficiënt \\(r\\) geldt:" },
        {
          soort: "lijst",
          items: [
            "Als \\(r \\leq -0{,}7\\) dan is er sprake van sterke negatieve samenhang.",
            "Als \\(-0{,}7 < r \\leq -0{,}3\\) dan is er sprake van matige negatieve samenhang.",
            "Als \\(-0{,}3 < r < 0\\) dan is er sprake van zwakke negatieve samenhang.",
            "Als \\(r = 0\\) dan is er geen samenhang.",
            "Als \\(0 < r < 0{,}3\\) dan is er sprake van zwakke positieve samenhang.",
            "Als \\(0{,}3 \\leq r < 0{,}7\\) dan is er sprake van matige positieve samenhang.",
            "Als \\(r \\geq 0{,}7\\) dan is er sprake van sterke positieve samenhang.",
          ],
        },
      ],
    },
    {
      titel: "Telproblemen",
      blokken: [{ soort: "p", tekst: "\\(C_n^p = \\binom{n}{p} = \\dfrac{n!}{p!\\,(n-p)!}\\)" }],
    },
    {
      titel: "Kansrekenen en statistiek",
      blokken: [
        { soort: "p", tekst: "Binomiale verdeling \\(X \\sim B(n,p)\\):" },
        { soort: "lijst", items: ["\\(E(X) = n \\cdot p\\)", "\\(\\mathrm{Var}(X) = n \\cdot p \\cdot (1-p)\\)"] },
        {
          soort: "p",
          tekst:
            "Voorwaarde voor het benaderen van de steekproevenverdeling van het steekproefgemiddelde \\(\\bar{X}\\) met een normale verdeling \\(N\\left(\\mu, \\dfrac{\\sigma}{\\sqrt{n}}\\right)\\): \\(n \\geq 30\\)",
        },
        {
          soort: "p",
          tekst:
            "Voorwaarden voor het benaderen van de steekproevenverdeling van de steekproefproportie \\(\\hat{P}\\) met een normale verdeling \\(N\\left(p, \\sqrt{\\dfrac{p(1-p)}{n}}\\right)\\): \\(n \\geq 30\\), \\(n \\cdot p \\geq 10\\) en \\(n \\cdot (1-p) \\geq 10\\)",
        },
      ],
    },
  ],
};

/** Per "niveau|vak-slug" de bijlagen die boven elk hoofdstuk van dat vak staan. */
const PER_VAK: Record<string, BijlagenSet> = {
  /* Kunstbeschouwing en filosofie Boost stond hier tot 1 december 2026. Die
     bijlagen krijg je niet op het examen (de vakfiche van de 3de graad zegt het
     letterlijk, die van de 2de graad noemt ze niet bij wat je krijgt), dus moet
     een kind de woorden kennen. KF_BOOST blijft staan voor als het ooit anders
     wordt. */
  "beyond-doorstroom|statistiek": STATISTIEK_BEYOND,
};

export function vindBijlagen(niveau: string | null | undefined, vakSlug: string): BijlagenSet | null {
  return PER_VAK[`${niveau ?? ""}|${vakSlug}`] ?? null;
}
