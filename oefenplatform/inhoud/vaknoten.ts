/*
  Een woordje bij een vak, boven de hoofdstukken.

  Alles hier is gewone tekst. Wil je iets aanpassen of er een noot bij zetten
  voor een ander vak, dan hoef je geen code te kennen: pas de zinnen hieronder
  aan, of zet er een blok bij in dezelfde vorm. De sleutel is de categorie en
  de slug van het vak zoals ze in het webadres staan, bijvoorbeeld
  /niveaus/start/engels wordt "start/engels".

  Staat er voor een vak niets, dan toont de pagina gewoon geen kadertje.

  Kim op 29 september 2026, over Engels bij 🌱 Start: "bij engels start moet er
  mss een tekst bij dat dit niet bij de onderwijsdoelen hoort maar dat we dit
  zelf graag hebben, en een goede basis op jongere leeftijd geen kwaad kan,
  zeker in de tijd dat kinderen sneller in aanraking komen met Engels."
*/


/*
  Kelly, een mama uit de testgroep, op 20 oktober 2026: haar zoon is niet
  sterk in Frans en begon bij de eerste oefening, een tekst. Die was te hoog
  gegrepen, en omdat ze bovenaan stond dacht hij dat het daarna nog moeilijker
  werd. De volgorde volgt de vakfiche van de Examencommissie, niet de
  moeilijkheid. Dat zeggen we nu boven Frans.
*/
const fransVolgorde =
  "De hoofdstukken staan in de volgorde van de vakfiche van de " +
  "Examencommissie, niet van makkelijk naar moeilijk. Een tekst lezen staat " +
  "bovenaan, maar is voor veel jongeren net het moeilijkste. Is Frans niet " +
  "je sterkste vak, begin dan gerust bij de woordenschat of de grammatica, " +
  "en kom later terug naar de teksten.";

export const vaknoten: Record<string, string> = {
  /*
    Kim op 29 november 2026: een heel kleine kennismaking met Frans voor het
    3de en 4de leerjaar, voor kinderen die er zin in hebben. Daar staat
    normaal nog geen Frans op het programma.
  */
  "ready/frans":
    "Dit is een vroege, speelse kennismaking met Frans, voor kinderen die het " +
    "graag willen. In het 3de en 4de leerjaar staat er normaal nog geen Frans " +
    "op het programma: dat begint pas in het 5de leerjaar. Hier leer je je " +
    "voorstellen, tellen tot 20 en de eerste woordjes van school, thuis en aan " +
    "tafel, met veel prenten. Niets moet, alles mag. Zeg de Franse woorden " +
    "gerust hardop, samen met een volwassene: zo onthoud je ze het best.",

  "start/engels":
    "Engels hoort niet bij de minimumdoelen van het lager onderwijs. Wij zetten " +
    "het er zelf bij, omdat we het graag aanbieden: kinderen komen vandaag veel " +
    "vroeger met Engels in aanraking, en een goede basis op jonge leeftijd kan " +
    "geen kwaad. Oefen dus gerust mee, maar weet dat je kind hier op school nog " +
    "niet op beoordeeld wordt.",

  "boost-doorstroom/natuurwetenschappen":
    "Dit is het vak voor de richtingen die hun wetenschappen in één examen " +
    "afleggen: economische wetenschappen, humane wetenschappen, moderne talen " +
    "en Latijn. Zit je in natuurwetenschappen, dan heb je de drie aparte vakken " +
    "biologie, chemie en fysica nodig in plaats van dit vak.",

  "boost-doorstroom/biologie":
    "Dit vak is er voor de richting natuurwetenschappen, die haar wetenschappen " +
    "in drie aparte examens aflegt: biologie, chemie en fysica. Volg je een " +
    "andere richting met één examen wetenschappen, dan heb je het vak " +
    "natuurwetenschappen nodig in plaats van dit vak.",

  "boost-doorstroom/chemie":
    "Dit vak is er voor de richting natuurwetenschappen, die haar wetenschappen " +
    "in drie aparte examens aflegt: biologie, chemie en fysica. Volg je een " +
    "andere richting met één examen wetenschappen, dan heb je het vak " +
    "natuurwetenschappen nodig in plaats van dit vak.",

  "boost-doorstroom/fysica":
    "Dit vak is er voor de richting natuurwetenschappen, die haar wetenschappen " +
    "in drie aparte examens aflegt: biologie, chemie en fysica. Volg je een " +
    "andere richting met één examen wetenschappen, dan heb je het vak " +
    "natuurwetenschappen nodig in plaats van dit vak.",

  "beyond-doorstroom/natuurwetenschappen":
    "Dit is het vak voor de richtingen die hun wetenschappen in één examen " +
    "afleggen, zoals economie-moderne talen, humane wetenschappen, Latijn en " +
    "moderne talen. Zit je in natuurwetenschappen of een andere richting met " +
    "drie examens wetenschappen, dan heb je de aparte vakken biologie, chemie " +
    "en fysica nodig in plaats van dit vak.",


  "beyond-doorstroom/biologie":
    "Dit vak is er voor de richtingen die hun wetenschappen in drie aparte " +
    "examens afleggen: biologie, chemie en fysica. Volg je een richting met één " +
    "examen wetenschappen, dan heb je het vak natuurwetenschappen nodig in " +
    "plaats van dit vak.",
  "beyond-doorstroom/chemie":
    "Dit vak is er voor de richtingen die hun wetenschappen in drie aparte " +
    "examens afleggen: biologie, chemie en fysica. Volg je een richting met één " +
    "examen wetenschappen, dan heb je het vak natuurwetenschappen nodig in " +
    "plaats van dit vak.",
  "beyond-doorstroom/statistiek":
    "Statistiek is een apart examen voor humane wetenschappen. Volg je een " +
    "andere richting, dan zit de statistiek die jij nodig hebt gewoon in " +
    "wiskunde gevorderd.",

  "beyond-doorstroom/bedrijfseconomie":
    "Dit vak is voor de richting economie-wiskunde. Het volgt het examen " +
    "bedrijfseconomie: fiscaliteit en boekhouden telt voor 50 procent, " +
    "financieel beleid voor 30 procent en strategische planning voor 20 " +
    "procent. Je krijgt het rekeningstelsel en een formularium erbij. De " +
    "leerstof is dezelfde als in dat stuk van bedrijfswetenschappen en recht, " +
    "dus de vragen en bundels zijn ook dezelfde. Hou een rekenmachine bij de hand.",

  "beyond-doorstroom/bedrijfswetenschappen-en-recht":
    "Dit vak is enkel voor de richting bedrijfswetenschappen. Het volgt het " +
    "examen bedrijfswetenschappen en recht: belastingen en boekhouden, " +
    "financieel beheer, strategie en marketing, sociaal recht, bedrijfsbeleid " +
    "en databanken. Hou een rekenmachine bij de hand.",

  "beyond-doorstroom/economie":
    "Dit vak is voor economie-wiskunde en bedrijfswetenschappen: zij leggen " +
    "allebei het examen algemene economie af.",

  "beyond-dubbele-finaliteit/economie":
    "Dit vak is voor de richting commerciële organisatie. Het volgt het " +
    "examen algemene economie van de dubbele finaliteit: de economie als " +
    "systeem telt voor 17,5 procent, de productmarkt voor 40 procent, de " +
    "conjunctuur voor 15 procent, internationale handel voor 17,5 procent en " +
    "onderzoekscompetenties voor 10 procent. De leerstof is lichter dan in " +
    "doorstroom. Bij een paar hoofdstukken leen je de bundel van doorstroom; " +
    "daar staat soms iets meer in dan je moet kennen. Hou een rekenmachine bij de hand.",

  "beyond-dubbele-finaliteit/bedrijfseconomie-en-boekhouden":
    "Dit vak is voor de richting commerciële organisatie. Het volgt het " +
    "examen bedrijfseconomie en boekhouden: fiscaliteit en boekhouden telt " +
    "voor 50 procent, strategische planning voor 35 procent en financieel " +
    "beleid voor 15 procent. Je krijgt het rekeningstelsel en een formularium " +
    "erbij. Veel hoofdstukken komen uit bedrijfswetenschappen en recht, zonder " +
    "de lonen en zonder de kerncijfers die je niet moet kennen. Bij die " +
    "hoofdstukken leen je de bundel van doorstroom; daar staat soms iets meer " +
    "in. Vier hoofdstukken over marketing en verkoop zijn nieuw, met een eigen " +
    "bundel. Hou een rekenmachine bij de hand.",

  "beyond-dubbele-finaliteit/commercieel-project":
    "Dit vak is het laatste examen van commerciële organisatie: je legt het " +
    "pas af als je voor alle andere vakken geslaagd bent. Het examen duurt " +
    "180 minuten op een laptop met Odoo, Word en Excel. Het ERP-pakket Odoo " +
    "telt voor 60 procent, documenten en data verwerken voor 40 procent. Hier " +
    "oefen je de kennis die je daarvoor nodig hebt. Oefen ook in Odoo zelf: op " +
    "odoo.com kan je gratis een proefversie starten. " +
    "Maak daar een offerte, zet ze om in een verkooporder en een factuur, en " +
    "volg een lead op in het CRM. Op de website van de Examencommissie staat " +
    "een oefenexamen om de vraagtypes uit te proberen.",

  "beyond-doorstroom/wiskunde":
    "Dit vak is voor economie-wiskunde, Latijn-wiskunde-wetenschappen en " +
    "wetenschappen-wiskunde. Het dekt de drie wiskunde-examens van die " +
    "richtingen samen. Examen G1 (analyse) zit in de eerste tien thema's, van " +
    "machten en logaritmen tot rijen. Examen G2 zit in de integralen, de " +
    "complexe getallen, de telproblemen, het kansrekenen en de statistiek. " +
    "Examen G3 zit in de matrices, de stelsels, de groepen, de ruimtemeetkunde " +
    "en het programmeren. Volg je een andere richting, ook bedrijfs- of " +
    "welzijnswetenschappen, dan heb je wiskunde basis nodig.",

  "beyond-doorstroom/fysica":
    "Dit vak is er voor de richtingen die hun wetenschappen in drie aparte " +
    "examens afleggen: biologie, chemie en fysica. Volg je een richting met één " +
    "examen wetenschappen, dan heb je het vak natuurwetenschappen nodig in " +
    "plaats van dit vak.",

  "spark/frans": fransVolgorde,

  // Kim, 29 november 2026: "zet je duidelijk daarna op het oefenplatform dat
  // dit iets extra is van ons en niet voor examencommissie".
  "spark/latijn":
    "Latijn in Spark is iets extra van Connectopia. Het hoort niet bij de " +
    "examens van de Examencommissie: die heeft geen Latijn in de 1ste graad. " +
    "Wij bieden het aan omdat Latijn op school al in het 1ste middelbaar " +
    "begint, en omdat wie later Latijn in Boost of Beyond kiest, zo een " +
    "goede basis heeft. De leerstof volgt het leerplan Klassieke talen van de " +
    "1ste graad van Katholiek Onderwijs Vlaanderen (oktober 2024).",

  "spark/duits":
    "Duits in Spark is iets extra van Connectopia: een eerste kennismaking " +
    "met Duits (niveau A1) voor wie er zin in heeft. Het hoort niet bij de " +
    "examens van de Examencommissie, en op school begint Duits meestal pas " +
    "in de 2de graad. In tien hoofdstukken leer je de eerste woorden en de " +
    "eerste grammatica, met een kort Duits tekstje bij elk hoofdstuk. Wie " +
    "verder wil, kan daarna door naar Duits in Boost. Alles is schriftelijk: " +
    "lezen, schrijven, woorden en grammatica.",

  "beyond-doorstroom/duits":
    "Duits is voor wie moderne talen of Latijn-moderne talen volgt. Je " +
    "oefent hier het schriftelijke deel van het examen: teksten lezen, " +
    "schrijven, woordenschat, cultuur en grammatica. De hoofdstukken volgen " +
    "de vakfiche van de Examencommissie. Spreken en luisteren oefen je het " +
    "best samen met iemand.",
  "boost-doorstroom/frans": fransVolgorde,

  "boost-dubbele-finaliteit/frans": fransVolgorde,

  "beyond-doorstroom/frans": fransVolgorde,

  "beyond-dubbele-finaliteit/frans": fransVolgorde,
};

/** De noot bij dit vak in deze categorie, of niets. */
/*
  Een opvallend groen kader bovenaan een vak, eventueel met een knop.

  Kim op 8 november 2026, over natuurwetenschappen welzijnswetenschappen: "dat
  moet er wel duidelijk bijstaan! anders gaan ze dit niet door hebben." En
  daarna: zet die hoofdstukken gewoon in het vak natuurwetenschappen, met een
  eigen kleur, "want zo staat er 1 vak natuurwetenschappen dat je kan
  aanpassen als het nodig is". Een leerling welzijnswetenschappen legt één
  examen af, en die vakfiche bevat alles van de gewone fiche 3DO plus een blok
  over het menselijk lichaam. Nagekeken lijn per lijn op Kims usb-stick. Zie
  ook lib/welzijn.ts.
*/
export type Wegwijzer = {
  titel: string;
  tekst: string;
  knop?: { label: string; href: string };
  /* true: bovenaan de keuze "Ik leer voor ..." (zie lib/leerrichting.ts). */
  richtingKeuze?: boolean;
  /* Hoofdstukken die wegvallen bij een keuze, herkend aan het begin van hun
     titel (lib/leerrichting.ts, valtWeg). "algemeen" geldt ook voor wie nog
     niets koos. */
  weglaten?: Partial<Record<"algemeen" | "humane" | "bedrijf" | "welzijn", string[]>>;
  /* De zin onder de knoppen, per keuze. Zonder tekst: de standaardzin. */
  keuzeUitleg?: Partial<Record<"algemeen" | "humane" | "bedrijf" | "welzijn" | "dg", string>>;
  /* Andere knoppen dan de standaard drie (zie components/RichtingKeuze.tsx). */
  knoppen?: { waarde: "algemeen" | "humane" | "bedrijf" | "welzijn"; label: string }[];
  /* Mag weg: een uitklapbaar lijstje, bv. per hoofdstuk wat er wegvalt. */
  lijstKop?: string;
  lijst?: { kop: string; tekst: string }[];
};

const wegwijzers: Record<string, Wegwijzer> = {

  /*
    Kim, 9 november 2026: één vak geschiedenis voor heel Beyond doorstroom,
    met duidelijk erbij wat bedrijfs- en welzijnswetenschappen niet nodig
    hebben. Zij volgen de vakfiche 3DDG, de anderen 3DDO. Vergeleken regel per
    regel met Kims werkdocument geschiedenis 3de graad. Geen enkel hoofdstuk
    valt helemaal weg, daarom een lijstje per hoofdstuk.
  */
  "beyond-doorstroom/geschiedenis": {
    titel: "Voor welke richting leer je?",
    tekst: "Kies je richting, dan krijg je enkel wat jouw examen vraagt, ook in het examen hier.",
    richtingKeuze: true,
    lijstKop: "Wat laten we dan weg? Bekijk het per hoofdstuk",
    lijst: [
      { kop: "Het historisch referentiekader", tekst: "niets, alles blijft staan." },
      { kop: "Restauratie, revolutie en het ontstaan van België", tekst: "verbindend en ontbindend nationalisme, het ontstaan van de Vlaamse beweging, de eenmaking van Duitsland en Bismarck." },
      { kop: "Industrialisatie en de sociale kwestie", tekst: "economisch liberalisme en kapitalisme als apart onderdeel, de geïndustrialiseerde regio's in België, hoe het kapitalisme ongelijkheid vergroot, hoe marxisme, sociaaldemocratie en christendemocratie opkwamen (hun ideeën ken je wel), het stemrecht in België, plattelandsvlucht, pendel- en seizoensarbeid, en coöperatie tegenover vakbond." },
      { kop: "Modern imperialisme, Congo en China", tekst: "het imperialisme in Azië, de VS, Japan en Rusland in Azië, de oprichting van de Congo-Vrijstaat, Stanley, de rol van leger, kerk en staat, en de binnenlandse problemen van China." },
      { kop: "De Eerste Wereldoorlog en de Russische revoluties", tekst: "de Volkenbond, het Veertienpuntenplan, het verloop in detail en alle Russische revoluties. Je kent wel de aanleiding en oorzaken, de overgang naar de loopgravenoorlog, de kantelpunten van 1917, het einde, de Duitse opmars in België en de Vrede van Versailles." },
      { kop: "Interbellum: totalitarisme en crisis", tekst: "de crisis van 1929 en de New Deal, de Mars op Rome, de opkomst van de NSDAP, de Conferentie van München en de appeasementpolitiek. De totalitaire regimes van Stalin, Mussolini en Hitler en het niet-aanvalspact ken je wel." },
      { kop: "De Tweede Wereldoorlog en de Holocaust", tekst: "het einde van de oorlog op de verschillende fronten en de Duitse opmars in België. Collaboratie en verzet ken je wel." },
      { kop: "Een nieuwe wereldorde: VN, Koude Oorlog en Europa", tekst: "de duurzame ontwikkelingsdoelen, de sterktes en zwaktes en de actuele uitdagingen van de VN, het verloop van de Koude Oorlog in detail (blokkade van Berlijn, Hongaarse opstand, bouw van de Muur, Brezjnev, Praagse Lente, SALT en SDI), de fasen van de Europese eenmaking en hoe de Europese instellingen werken. Wat ze mogen beslissen ken je wel." },
      { kop: "Dekolonisatie en de wereld van vandaag", tekst: "de dekolonisatie in Afrika en Azië in het algemeen, de gevolgen van de dekolonisatie, het verband met de Koude Oorlog, wat dekolonisatie vandaag nog betekent, en de vraag of Rusland-Oekraïne een nieuwe Koude Oorlog is. Congo, Israël-Palestina en de machtsverhoudingen sinds 1990 ken je wel." },
      { kop: "België na 1945", tekst: "het sociaal pact, de verzorgings- en welvaartsstaat, Leuven Vlaams, de staatshervormingen stap voor stap en de actuele debatten. De breuklijnen, de koningskwestie, de verzuiling en de bestuursniveaus ken je wel." },
      { kop: "Denken, kunst en emancipatie", tekst: "abolitionisme, sociaal darwinisme, eugenetica, de emancipatie van de vrouw, de jongerencultuur en de actuele protestbewegingen. De seksuele revolutie, holebi- en transrechten, de strijd tegen rassenscheiding in de VS en de kunststromingen ken je wel." },
      { kop: "Redeneren met historische bronnen", tekst: "zelf een onderzoeksvraag maken, representativiteit, de bewerking en presentatie van een bron, en bronnen met elkaar vergelijken. Bruikbaarheid en betrouwbaarheid ken je wel." },
      { kop: "Beeldvorming, vergelijken en verleden-heden-toekomst", tekst: "enkel een paar vergelijkingspunten: (neo)kolonialisme, wij-zij-denken, levensbeschouwing en economische systemen." },
      { kop: "De Volksrepubliek China: van Mao tot Xi", tekst: "de gevolgen van de machtsovername van Mao en China in Afrika." },
      { kop: "De Israëlisch-Palestijnse kwestie", tekst: "niets, alles blijft staan." },
      { kop: "Denkstromingen en kunststromingen van de 19de en 20ste eeuw", tekst: "abolitionisme, sociaal darwinisme en eugenetica. De andere denkstromingen en de kunststromingen ken je wel." },
      { kop: "Kunst en cultuur analyseren met het stappenplan", tekst: "niets, alles blijft staan." },
    ],
  },
  /*
    Kim, 9 november 2026: eerst wiskunde Beyond in orde, en "niet teveel
    aanbieden of teveel tekst". Eén vak wiskunde basis voor vijf richtingen.
    Welzijnswetenschappen (fiche 2027_wiskunde_3DO_WEL) heeft geen
    tweedegraadsfuncties en geen tweedegraadsvergelijkingen; die laten we weg.
    Bedrijfswetenschappen (2027_wiskunde_3DO_BED) heeft extra hoofdstukken die
    met "Bedrijfswetenschappen:" beginnen; enkel wie dat kiest, ziet ze.
  */
  "beyond-doorstroom/wiskunde-basis": {
    titel: "Voor welke richting leer je?",
    tekst: "Kies je richting, dan krijg je enkel wat jouw examen vraagt, ook in het examen hier.",
    richtingKeuze: true,
    weglaten: {
      algemeen: ["Bedrijfswetenschappen:"],
      welzijn: ["Bedrijfswetenschappen:", "Tweedegraads"],
    },
    keuzeUitleg: {
      algemeen: "Voor humane wetenschappen, moderne talen en Latijn-moderne talen.",
      bedrijf: "Onderaan staan de extra hoofdstukken die jouw examen ook vraagt.",
      welzijn: "Tweedegraadsfuncties en tweedegraadsvergelijkingen laten we weg: jouw examen vraagt ze niet.",
    },
  },
  /*
    Kim, 9 november 2026: "kunnen we bij natuurwetenschappen niet hetzelfde
    doen als wiskunde en geschiedenis", "dat alles overal hetzelfde is". De
    blauwe hoofdstukken (lib/welzijn.ts) staan er enkel als je
    welzijnswetenschappen kiest, en dan zitten ze ook in het examen.
  */
  "beyond-doorstroom/natuurwetenschappen": {
    titel: "Voor welke richting leer je?",
    tekst: "Kies je richting, dan krijg je enkel wat jouw examen vraagt, ook in het examen hier.",
    richtingKeuze: true,
    weglaten: {
      algemeen: ["Welzijnswetenschappen:"],
      bedrijf: ["Welzijnswetenschappen:"],
    },
    keuzeUitleg: {
      bedrijf: "Je krijgt alle hoofdstukken van het gewone examen natuurwetenschappen.",
      welzijn:
        "Onderaan staan in het blauw de extra hoofdstukken over het menselijk lichaam die jouw examen ook vraagt.",
    },
  },
};

/*
  Kim, 26 november 2026, na een mail van een ouder: humane wetenschappen
  (fiche 3DDO) en welzijnswetenschappen (fiche 3DDG) leggen elk een ander
  examen sociale en gedragswetenschappen af. Nagekeken op Kims usb-stick:
  humane wetenschappen krijgt een groot blok politieke wetenschappen (titels
  met "Humane wetenschappen:"), en heeft geen opvoeden in bijzondere
  contexten (deel 2 van de pedagogische modellen) en geen communicatieve
  vaardigheden. Wie nog niets koos, ziet alles.
*/
const SGW_ENKEL_WELZIJN = [
  "Pedagogische modellen en opvoeden in bijzondere contexten — deel 2",
  "Pedagogische modellen en opvoeden in bijzondere contexten — pittig",
  "Communicatieve vaardigheden",
];
wegwijzers["beyond-doorstroom/sociale-en-gedragswetenschappen"] = {
  titel: "Voor welke richting leer je?",
  tekst: "Kies je richting, dan krijg je enkel wat jouw examen vraagt, ook in het examen hier.",
  richtingKeuze: true,
  knoppen: [
    { waarde: "humane", label: "Humane wetenschappen" },
    { waarde: "welzijn", label: "Welzijnswetenschappen" },
  ],
  weglaten: {
    algemeen: [],
    humane: SGW_ENKEL_WELZIJN,
    welzijn: ["Humane wetenschappen:"],
    bedrijf: ["Humane wetenschappen:"],
  },
  keuzeUitleg: {
    algemeen: "Je ziet nu alle hoofdstukken. Kies je richting, dan laten we weg wat niet op jouw examen komt.",
    humane:
      "Je krijgt de hoofdstukken over politiek erbij. Opvoeden in bijzondere contexten en communicatieve vaardigheden laten we weg: jouw examen vraagt ze niet.",
    welzijn:
      "De hoofdstukken over politiek laten we weg: die horen enkel bij humane wetenschappen.",
  },
};

export function vindWegwijzer(niveau: string, vak: string): Wegwijzer | undefined {
  return wegwijzers[`${niveau}/${vak}`];
}

export function vindVaknoot(niveau: string, vak: string): string | undefined {
  return vaknoten[`${niveau}/${vak}`];
}
