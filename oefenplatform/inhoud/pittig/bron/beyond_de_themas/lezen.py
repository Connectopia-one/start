"""Een Duitse tekst lezen — pittig (🌍 Beyond doorstroom, Duits).

Eigen teksten op B1-niveau en vragen binnen de leerstof van
beyond/bron/de3_lezen.py: onderwerp, hoofdgedachte, hoofdpunten, gericht
informatie zoeken, voorspellen, het communicatiemodel en woorden afleiden.
Enkel schriftelijk."""
from .vormen import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus

VRAGEN = [
    casus("Lies den Text.\n\nEhrenamt: Jugendliche helfen mit\n\nIn Deutschland engagieren sich fast ein Drittel der Jugendlichen "
          "ehrenamtlich, zum Beispiel im Sportverein, bei der Feuerwehr oder in einem Altenheim. Sie bekommen dafür kein Geld. "
          "Trotzdem lohnt es sich, sagen viele: Man lernt neue Menschen kennen, übernimmt Verantwortung und sammelt Erfahrungen "
          "für den späteren Beruf. Manche Firmen achten bei einer Bewerbung sogar darauf. Kritiker warnen aber, dass Schülerinnen "
          "und Schüler neben Schule und Ehrenamt auch genug Zeit zum Ausruhen brauchen.", [
        mk("Wat is de hoofdgedachte van de tekst?",
           ["Vrijwilligerswerk levert jongeren veel op, al moeten ze ook rust nemen.",
            "Jongeren worden voor hun werk bij de brandweer en in de sportclub goed betaald.",
            "Bedrijven nemen voortaan enkel nog jongeren aan die al vrijwilligerswerk deden.",
            "Een derde van de jongeren werkt in een rusthuis."], 0,
           "De tekst noemt de voordelen (lohnt sich) en sluit af met een waarschuwing (Kritiker warnen aber). Bedrijven letten er soms op, maar dat is niet de hoofdzaak."),
        tabel("Staat dit in de tekst?",
              [("Vrijwilligers krijgen een kleine vergoeding.", F), ("Je leert verantwoordelijkheid opnemen.", J),
               ("Sommige bedrijven kijken naar vrijwilligerswerk als je solliciteert.", J), ("Alle jongeren doen aan vrijwilligerswerk.", F)],
              "Sie bekommen kein Geld. Fast ein Drittel, dus ongeveer een op drie, niet iedereen."),
        keuze("Het woord ehrenamtlich betekent [[*zonder loon, als vrijwilliger|als betaalde studentenjob|enkel tijdens de vakantie]].",
              "Ehrenamt: werk uit eer, niet voor geld. Sie bekommen dafür kein Geld."),
    ]),
    casus("Lies den Leserbrief.\n\nIch finde es falsch, dass immer mehr Geschäfte in unserer Innenstadt schließen. Natürlich ist "
          "Online-Shopping bequem: Man bestellt abends vom Sofa aus, und am nächsten Tag ist das Paket da. Aber wer berät uns noch, "
          "wenn es keine Verkäufer mehr gibt? Außerdem fahren jeden Tag Hunderte Lieferwagen durch die Stadt. Deshalb kaufe ich, "
          "so oft es geht, im Laden um die Ecke. – Martina K., Freiburg", [
        mk("Welke soort tekst is dit?",
           ["een opiniërende tekst", "een prescriptieve tekst over online winkelen", "een narratieve tekst over een dag in Freiburg", "een informatieve tekst zonder mening"], 0,
           "Ich finde es falsch: de schrijfster geeft haar mening in een lezersbrief."),
        tabel("Welke argumenten gebruikt Martina?",
              [("Er is niemand meer om je raad te geven.", J), ("Online winkelen is te duur.", F), ("Er rijden veel bestelwagens door de stad.", J)],
              "Wer berät uns noch? en Hunderte Lieferwagen. Over prijzen zegt ze niets."),
        mk("Wat geeft Martina toe aan de andere kant?",
           ["Online bestellen is handig.", "Winkels in de binnenstad zijn te klein.", "Verkopers geven slechte raad.", "Pakjes komen vaak te laat."], 0,
           "Natürlich ist Online-Shopping bequem: natuurlijk is het makkelijk. Daarna volgt aber."),
    ]),
    sorteer("Hoofdpunt of detail bij de hoofdgedachte 'Een gsm-vrije week was voor onze klas een goede ervaring'?", ["hoofdpunt", "detail"],
            [("We praatten in de pauze meer met elkaar.", "hoofdpunt"), ("Mijn gsm is blauw.", "detail"), ("Veel leerlingen sliepen beter.", "hoofdpunt"),
             ("De week begon op 3 maart.", "detail"), ("We konden ons beter concentreren in de les.", "hoofdpunt"), ("Onze klas telt 24 leerlingen.", "detail")],
            "Een hoofdpunt ondersteunt de hoofdgedachte. Een kleur, een datum of een aantal zijn details."),
    volgorde("In welke volgorde pak je een leestekst op het examen het best aan?",
             ["titel en beeld bekijken en voorspellen", "de vraag lezen", "de juiste plaats in de tekst zoeken", "die plaats grondig lezen en antwoorden"],
             "Eerst voorspellen, dan weten wat je zoekt, dan gericht zoeken en lezen."),
    koppel("Wat betekent het woord? Splits het in zijn delen.",
           [("das Schwimmbad", "het zwembad"), ("der Wochenmarkt", "de weekmarkt"), ("die Haustür", "de voordeur"), ("das Lieblingsessen", "het lievelingseten")],
           ["het weekend", "de huiskamer"], "Schwimm + Bad, Woche + Markt, Haus + Tür, Liebling + Essen."),
    mk("'Die Ausstellung ist nicht nur für Kinder, sondern auch für Erwachsene interessant.' Voor wie is de tentoonstelling?",
       ["voor jong en oud", "alleen voor kinderen", "alleen voor volwassenen", "voor niemand in het bijzonder"], 0,
       "Nicht nur ..., sondern auch ...: niet alleen ..., maar ook ..."),
    mk("'Der Eintritt ist frei, eine Anmeldung ist aber erforderlich.' Wat moet je doen?",
       ["je vooraf inschrijven", "toegang betalen aan de kassa", "een identiteitskaart tonen", "niets, gewoon binnenwandelen"], 0,
       "Frei: gratis. Erforderlich: nodig. Je moet je dus wel inschrijven."),
    tabel("Is dit een onderwerp of een hoofdgedachte bij een tekst over energie sparen?",
          [("energie sparen thuis", "onderwerp"), ("Met kleine gewoontes bespaar je veel energie.", "hoofdgedachte"),
           ("het verbruik van huishoudens", "onderwerp"), ("Wie de verwarming een graad lager zet, spaart geld en het klimaat.", "hoofdgedachte")],
          "Een onderwerp zijn enkele woorden. Een hoofdgedachte is een volledige zin met de boodschap.", kolommen=["onderwerp", "hoofdgedachte"]),
    sleep("Na [[doch]] of aber volgt vaak de belangrijkste boodschap. Een zin met [[deshalb]] toont wat er het gevolg van is.",
          ["zum Beispiel", "zuerst"], "Doch is een tegenstelling, deshalb een gevolg. Zum Beispiel en zuerst passen hier niet."),
    casus("Lies den Text.\n\nMein Austauschjahr in Kanada\n\nAls ich im August in Toronto ankam, war alles fremd: die Sprache, das Essen und "
          "sogar die Schule. Unterricht gab es nur bis 15 Uhr, danach trafen sich alle in Clubs. Ich habe Eishockey ausprobiert und war "
          "am Anfang furchtbar schlecht. Im Winter war es oft minus zwanzig Grad. Inzwischen spreche ich fließend Englisch und habe "
          "Freunde fürs Leben gefunden. Ich würde jedem empfehlen, so ein Jahr zu machen.", [
        mk("Wat is de hoofdgedachte?",
           ["Het uitwisselingsjaar was eerst vreemd, maar werd een heel rijke ervaring.",
            "In Canada is het in de winter altijd veel te koud om nog buiten te komen of te sporten.",
            "IJshockey is een sport die je als nieuwkomer al in een paar weken onder de knie krijgt.",
            "Canadese scholen hebben veel te lange lesdagen."], 0,
           "Am Anfang fremd, inzwischen fließend Englisch en Freunde fürs Leben, en ze raadt het iedereen aan."),
        inv("Tot hoe laat duurden de lessen? Schrijf het uur als getal.", ["15", "15 uur", "15 Uhr", "15u"],
            "Unterricht gab es nur bis 15 Uhr."),
        keuze("Met Inzwischen beschrijft de schrijver [[*hoe het nu gaat|hoe het in het begin was|wat hij volgend jaar plant]].",
              "Inzwischen betekent intussen: de toestand nu, tegenover am Anfang."),
    ]),
    inv("'Die Praxis bleibt vom 23. Dezember bis zum 2. Januar geschlossen.' Op welke dag in januari is de praktijk weer open? Schrijf het getal.", ["3", "drie"],
        "Bis zum 2. Januar geschlossen: op 3 januari gaat ze weer open."),
    mk("Een tekst heeft de titel 'Fünf Tipps gegen Prüfungsstress'. Wat verwacht je?",
       ["raad om rustig te blijven voor examens", "een verhaal over een mislukt examen", "uitslagen van een examen", "een klacht over te veel examens"], 0,
       "Tipps gegen Prüfungsstress: tips tegen examenstress. Een prescriptieve tekst."),
    open_("Lies: 'Immer mehr Menschen in Deutschland verzichten auf Fleisch. Sie wollen gesünder leben und das Klima schützen. Viele essen aber noch gern Fisch.' Schrijf het onderwerp in enkele Nederlandse woorden en de hoofdgedachte in één zin.",
          "Onderwerp: minder vlees eten. Hoofdgedachte: steeds meer Duitsers eten geen vlees meer, voor hun gezondheid en het klimaat.",
          "Verzichten auf: afzien van. Het onderwerp zijn enkele woorden, de hoofdgedachte een volledige zin."),
    koppel("Welke vraag hoort bij welk stukje uit een advertentie?",
           [("Wann beginnt der Kurs?", "Start: 4. März"), ("Was kostet der Kurs?", "Gebühr: 80 Euro"), ("Wo findet er statt?", "Ort: Volkshochschule, Raum 12"), ("Wer darf mitmachen?", "Für alle ab 16 Jahren")],
           ["Dauer: zehn Wochen"], "Wann: tijd. Was kostet: prijs. Wo: plaats. Wer: personen."),
    keuze("'Das Museum ist montags geschlossen, an allen anderen Tagen geöffnet.' Je kan het museum bezoeken op [[*zaterdag|maandag|geen enkele dag]].",
          "Enkel op maandag gesloten."),
    casus("Lies den Text.\n\nNeu in der Mensa: Ab Oktober gibt es jeden Tag ein vegetarisches Gericht. Am Donnerstag ist die ganze Mensa "
          "fleischfrei. Die Schülervertretung hatte das gefordert, weil viele Schüler weniger Fleisch essen wollen. Nicht alle sind "
          "zufrieden: Einige Eltern finden, dass ihre Kinder ohne Fleisch nicht satt werden.", [
        tabel("Klopt dit over de refter?",
              [("Op donderdag is er geen vlees in de refter.", J), ("Vanaf oktober is er elke dag enkel vegetarisch eten.", F), ("Het idee kwam van de leerlingenraad.", J)],
              "Jeden Tag ein vegetarisches Gericht: elke dag één vegetarisch gerecht, niet enkel vegetarisch. Die Schülervertretung hatte das gefordert."),
        mk("Waarom zijn sommige ouders niet tevreden?",
           ["Ze denken dat hun kinderen niet genoeg eten krijgen.", "Ze vinden vegetarische gerechten veel te duur voor een schoolrefter.", "Ze willen dat er elke dag ook vis op het menu van de refter staat.", "Ze vinden de refter te druk."], 0,
           "Ohne Fleisch nicht satt werden: zonder vlees niet verzadigd raken."),
        inv("Welk Duits woord in de tekst betekent zonder vlees?", ["fleischfrei"],
            "Fleischfrei: vrij van vlees. Zo ook alkoholfrei, autofrei."),
    ]),
    mk("'Bei Regen fällt das Konzert im Park aus. Es findet dann in der Stadthalle statt.' Wat gebeurt er als het regent?",
       ["Het concert verhuist naar de stadshal.", "Het concert wordt helemaal geschrapt.", "Het concert begint later in het park.", "Het concert wordt een week uitgesteld."], 0,
       "Fällt im Park aus, findet dann in der Stadthalle statt: niet in het park, wel in de stadshal."),
    inv("'Bitte lassen Sie Ihr Fahrrad nicht vor dem Eingang stehen.' Waar mag je je fiets niet laten staan? Vul aan: voor de ...", ["ingang"],
        "Der Eingang: de ingang. Der Ausgang: de uitgang."),
    keuze("Je kent het woord Bürgersteig niet. In de zin 'Kinder sollen auf dem Bürgersteig gehen, nicht auf der Straße' betekent het [[*het voetpad|het fietspad|de parking]].",
          "Tegenover der Straße en voor wie te voet gaat (gehen): het voetpad."),
    tabel("Welke strategie helpt bij lezen?",
          [("Bepalen of een onbekend woord belangrijk is voor je het opzoekt.", J), ("Elk woord vertalen voor je verder leest.", F),
           ("Letten op signaalwoorden zoals zuerst en danach.", J), ("De titel overslaan om tijd te winnen.", F)],
          "Op het examen heb je geen tijd om alles op te zoeken. Titel en signaalwoorden helpen je net."),
    mk("Van wie komt de tekst 'Liebe Fahrgäste, wegen einer Störung fahren heute keine Züge zwischen Köln und Bonn'?",
       ["van een spoorwegmaatschappij", "van een reisbureau dat vakanties verkoopt", "van een reiziger die klaagt", "van een fietsclub"], 0,
       "Liebe Fahrgäste: beste reizigers. De spoorwegmaatschappij meldt een storing."),
    open_("Je leest: 'Im Sommer ist das Freibad bis 21 Uhr geöffnet, im September nur bis 19 Uhr.' Je wil op 10 september om 19.30 uur zwemmen. Kan dat? Leg uit in het Nederlands.",
          "Nee, in september gaat het openluchtzwembad al om 19 uur dicht.",
          "Im September nur bis 19 Uhr: 19.30 uur is te laat."),
]
