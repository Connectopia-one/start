# Natuurquiz Spark (natuurwetenschappen, 1ste graad). Kim, 8 december 2026.
# Elke meerkeuzevraag: (onderdeel, vraag, [juist, fout, fout, fout], uitleg)
# Elke juist/fout-vraag: (onderdeel, uitspraak, True of False, uitleg)
TITEL = "Natuurquiz Spark"
KOP = "Klaar voor de natuurquiz?"
ONDERDELEN = [
    "Cellen", "Fotosynthese", "Het menselijk lichaam", "Voortplanting", "Ecologie",
    "Stoffen en mengsels", "Massadichtheid", "Energie, kracht en snelheid", "Meten en veilig werken",
    "Wetenschappelijk onderzoek",
]
VRAGEN = [
    (0, "In welk celonderdeel zit de erfelijke informatie?", ["in de celkern", "in het celmembraan", "in de vacuole", "in de celwand"], "De celkern stuurt de cel aan. Daar zit de erfelijke informatie."),
    (0, "Wat is een weefsel?", ["een groep gelijke cellen met dezelfde taak", "één losse cel", "een orgaan van een plant, zoals een blad of een wortel", "een stof in het bloed"], "Spierweefsel bestaat bijvoorbeeld uit spiercellen die samen kunnen samentrekken."),
    (0, "Een dierlijke cel heeft een celwand.", False, "Een celwand en bladgroenkorrels vind je enkel bij plantencellen."),
    (0, "Zet van klein naar groot: cel, orgaan, weefsel, organisme.", ["cel, weefsel, orgaan, organisme", "cel, orgaan, weefsel, organisme", "weefsel, cel, orgaan, organisme", "orgaan, cel, weefsel, organisme"], "Cellen vormen weefsels, weefsels vormen organen, en samen vormen ze een organisme."),
    (0, "Met een microscoop bekijk je cellen die je met het blote oog niet ziet.", True, "Cellen zijn meestal veel te klein om zonder vergroting te zien."),

    (1, "Welk gas geeft een plant af bij de fotosynthese?", ["zuurstof", "koolstofdioxide", "stikstof", "waterdamp alleen"], "Een plant neemt koolstofdioxide en water op en maakt met zonlicht suikers. Daarbij komt zuurstof vrij."),
    (1, "Met welk deel neemt een plant water uit de bodem op?", ["met haar wortels", "met haar bladeren", "met haar bloemen", "met haar zaden"], "Het water gaat van de wortels via de stengel naar de bladeren."),
    (1, "Een plant gebruikt zelf ook zuurstof.", True, "Een plant doet ook aan celademhaling, dag en nacht. Overdag maakt ze wel meer zuurstof dan ze gebruikt."),
    (1, "Hoe heten de kleine openingen in een blad waarlangs gassen in en uit gaan?", ["huidmondjes", "bladnerven", "wortelharen", "bladgroenkorrels"], "Huidmondjes zitten vooral aan de onderkant van het blad."),
    (1, "De energie in het vlees dat je eet, komt oorspronkelijk van de zon.", True, "Het dier at planten, en planten haalden hun energie uit zonlicht."),

    (2, "Waar komt de zuurstof uit de lucht in je bloed terecht?", ["in de longblaasjes", "in de maag", "in de nieren", "in de rechterkamer van het hart"], "Rond de longblaasjes liggen kleine bloedvaatjes. Daar gaat zuurstof het bloed in."),
    (2, "Wat doen de rode bloedcellen?", ["ze vervoeren zuurstof", "ze vechten tegen ziektekiemen", "ze helpen een wonde te sluiten", "ze verteren vetten"], "Witte bloedcellen verdedigen je, bloedplaatjes helpen bij een wonde."),
    (2, "Welk orgaan maakt urine?", ["de nier", "de blaas", "de lever", "de maag"], "De nieren filteren het bloed. De urine gaat dan via de urineleider naar de blaas."),
    (2, "De maag maakt gal om vetten te verteren.", False, "Gal wordt gemaakt door de lever en opgeslagen in de galblaas."),
    (2, "Een slagader voert bloed van het hart weg.", True, "Slagaders voeren bloed weg van het hart, aders voeren bloed naar het hart toe."),

    (3, "Wat is het verschil tussen seksuele en aseksuele voortplanting?", ["bij seksuele voortplanting zijn er twee ouders en geslachtscellen nodig", "aseksuele voortplanting komt enkel bij dieren voor", "bij aseksuele voortplanting zijn er altijd twee ouders", "er is geen verschil"], "Bij aseksuele voortplanting ontstaat een nieuw individu uit één ouder, bijvoorbeeld een stek."),
    (3, "Hoe noem je het als stuifmeel op de stempel van een bloem terechtkomt?", ["bestuiving", "bevruchting", "kieming", "stekken"], "Na de bestuiving kan de bevruchting volgen."),
    (3, "Waar groeit een baby tijdens de zwangerschap?", ["in de baarmoeder", "in de eierstok", "in de eileider", "in de maag"], "De bevruchte eicel nestelt zich in het slijmvlies van de baarmoeder."),
    (3, "Een eicel en een zaadcel zijn allebei geslachtscellen.", True, "Bij de bevruchting smelten ze samen."),
    (3, "Een stukje van een plant afsnijden en het laten wortelen is seksuele voortplanting.", False, "Dat is stekken, een vorm van aseksuele voortplanting. Er is maar één ouderplant."),

    (4, "Wat is een biotoop?", ["de plaats waar een organisme leeft", "een soort voedsel", "een meetinstrument", "een dier dat planten eet"], "Een vijver, een bos of een weide zijn biotopen."),
    (4, "Welke factor is abiotisch?", ["de temperatuur", "een konijn", "een paddenstoel", "een eik"], "Abiotische factoren zijn niet-levend: licht, temperatuur, water, bodem."),
    (4, "Wat doen reducenten?", ["ze breken dode resten af", "ze maken voedsel met zonlicht", "ze eten andere dieren", "ze bestuiven bloemen"], "Schimmels, bacteriën en regenwormen maken van dode resten weer voedingsstoffen voor de bodem."),
    (4, "In de keten gras, konijn, vos verdwijnen alle vossen. Wat gebeurt er eerst?", ["er komen meer konijnen", "er komt meer gras", "de konijnen sterven uit", "er verandert niets"], "De konijnen worden niet meer opgegeten. Daarna kan er minder gras overblijven."),
    (4, "Een exoot is een plant of dier dat hier van nature niet voorkomt.", True, "Exoten werden door de mens meegebracht. Sommige verdringen de inheemse soorten."),

    (5, "Wat zijn de drie aggregatietoestanden?", ["vast, vloeibaar en gasvormig", "warm, lauw en koud", "zuiver, gemengd, opgelost en verdund", "licht, zwaar en leeg"], "IJs, water en waterdamp zijn dezelfde stof in drie toestanden."),
    (5, "Hoe heet de overgang van vast naar vloeibaar?", ["smelten", "stollen", "verdampen", "condenseren"], "Het omgekeerde, van vloeibaar naar vast, heet stollen."),
    (5, "Het chemisch symbool Fe staat voor ijzer.", True, "Fe komt van het Latijnse woord ferrum."),
    (5, "Waarom beslaat een raam in de winter aan de binnenkant?", ["waterdamp uit de lucht condenseert op het koude glas", "het regent door het raam", "het glas wordt vloeibaar", "er lekt water uit de muur"], "Warme, vochtige lucht koelt af tegen het glas. De waterdamp wordt dan weer water."),
    (5, "Smelten van ijs is een chemisch verschijnsel.", False, "Bij smelten blijft het dezelfde stof, water. Het is een fysisch verschijnsel."),

    (6, "Een voorwerp heeft een massa van 300 g en een volume van 100 cm³. Wat is de massadichtheid?", ["3 g/cm³", "30 g/cm³", "0,3 g/cm³", "400 g/cm³"], "Massadichtheid = massa gedeeld door volume: 300 : 100 = 3 g/cm³."),
    (6, "Een stuk kurk drijft op water. Wat weet je dan?", ["kurk heeft een kleinere massadichtheid dan water", "kurk heeft een grotere massadichtheid dan water", "kurk is zwaarder dan water", "kurk heeft geen massa"], "Wat minder dicht is dan water, drijft."),
    (6, "Massadichtheid hangt af van hoe groot je stuk is.", False, "Massadichtheid is een stofeigenschap. Een klein en een groot stuk ijzer hebben dezelfde massadichtheid."),
    (6, "Het water in een maatcilinder stijgt van 50 mL naar 65 mL als je er een moer in laat zakken. Wat is het volume van de moer?", ["15 cm³", "65 cm³", "50 cm³", "115 cm³"], "Het verschil is 15 mL, en 1 mL is 1 cm³. Dat is de onderdompelingsmethode."),
    (6, "Een ijsblokje drijft op water omdat ijs minder dicht is dan vloeibaar water.", True, "Water zet uit als het bevriest. Daardoor is ijs minder dicht en drijft het."),

    (7, "Wat is de eenheid van kracht?", ["newton", "kilogram", "joule", "meter per seconde"], "Kracht druk je uit in newton (N)."),
    (7, "Iemand legt 100 m af in 20 s. Wat is de snelheid?", ["5 m/s", "20 m/s", "120 m/s", "2000 m/s"], "Snelheid = afstand gedeeld door tijd: 100 : 20 = 5 m/s."),
    (7, "Welke kracht trekt alles naar de aarde toe?", ["de zwaartekracht", "de wrijvingskracht", "de spierkracht", "de magnetische kracht"], "Door de zwaartekracht valt een bal terug naar beneden."),
    (7, "Hoeveel km/h is 10 m/s?", ["36 km/h", "10 km/h", "100 km/h", "3,6 km/h"], "Van m/s naar km/h vermenigvuldig je met 3,6."),
    (7, "Twee kinderen trekken even hard aan een touw, maar in tegengestelde zin. Het touw blijft stilliggen.", True, "De krachten heffen elkaar op. Het touw is in evenwicht."),

    (8, "Je morst een product op de werktafel. Wat doe je?", ["je meldt het meteen aan de leerkracht", "je veegt het met je hand weg", "je laat het liggen", "je ruikt eraan om te weten wat het is"], "Zo kan het veilig opgeruimd worden."),
    (8, "Wat is de SI-eenheid van massa?", ["de kilogram", "de gram", "de liter", "de newton"], "De kilogram is de basiseenheid voor massa."),
    (8, "Hoeveel liter is 250 mL?", ["0,25 L", "2,5 L", "25 L", "0,025 L"], "1 L is 1000 mL, dus 250 mL is 0,25 L."),
    (8, "Je moet 25 mL water afmeten. Welk instrument kies je?", ["een maatcilinder", "een thermometer", "een liniaal", "een weegschaal voor personen"], "Met een maatcilinder lees je een volume nauwkeurig af."),
    (8, "De graad Celsius is de SI-eenheid van temperatuur.", False, "De SI-eenheid van temperatuur is de kelvin. In het dagelijks leven gebruiken we wel graden Celsius."),

    (9, "Waarmee begint een wetenschappelijk onderzoek?", ["met een onderzoeksvraag", "met de conclusie", "met de grafiek", "met het opruimen"], "Daarna volgen een hypothese, een plan, metingen en een conclusie."),
    (9, "Wat is een hypothese?", ["een verwachting die je vooraf opschrijft en daarna test", "het eindresultaat van een proef", "een meetinstrument", "een tabel met alle metingen die je tijdens de proef deed"], "Na het onderzoek weet je of je verwachting klopte."),
    (9, "Waarom herhaal je een meting een paar keer?", ["om toevallige fouten op te sporen", "omdat het verplicht is", "om meer tijd te hebben", "om een andere uitkomst te krijgen die beter past bij je hypothese"], "Komen de metingen ongeveer overeen, dan is je resultaat betrouwbaarder."),
    (9, "Als je hypothese niet uitkomt, is je onderzoek mislukt.", False, "Ook dan heb je iets geleerd: je weet nu dat je verwachting niet klopte."),
    (9, "Je test of planten sneller groeien met meer licht. Je geeft alle planten evenveel water.", True, "Je verandert maar één ding, het licht. Al de rest houd je gelijk."),
]
