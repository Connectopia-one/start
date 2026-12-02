# -*- coding: utf-8 -*-
"""🔭 Uitdagingshoek — De ruimte, deel 6: Kims reeks "Deel 5", aangevuld.

Kim gaf op 2 december 2026 een nieuwe reeks van tien ruimtevragen. Zeven
stonden inhoudelijk al in deel 1 tot 5 (dezelfde kant van de maan, Uranus op
zijn kant, de quasar, ruimteschroot, sterlicht ontleden, donkere energie en de
meren op Titan). De drie nieuwe (de Dysonbol, antimaterie en de
Schwarzschild-straal) staan hier, met zeventien eigen vragen erbij. De opties
zijn herschreven zodat het juiste antwoord niet telkens het langste is.
"""

VAK = "De ruimte"
BESTAND = "de-ruimte.json"
TITEL = "Dysonbollen, antimaterie en verre werelden"
VOLGORDE = 6

VRAGEN = [
    {
        "type": "meerkeuze",
        "vraag": "Sterrenkundigen en sciencefictionschrijvers praten soms over een Dysonbol. Wat is dat?",
        "opties": [
            "Een reusachtige bouwconstructie rond een ster, die bijna al haar energie opvangt",
            "Een supercomputer die de banen van alle planeten in het zonnestelsel tegelijk berekent",
            "Een krachtveld rond een ruimtestation dat de astronauten tegen kosmische straling beschermt",
            "Een bolvormige ruimtetelescoop die in alle richtingen tegelijk de hemel afspeurt",
        ],
        "antwoord": 0,
        "uitleg": r"De natuurkundige Freeman Dyson bedacht het in \(1960\) als gedachte-experiment. Een beschaving die steeds meer energie nodig heeft, zou op den duur haar ster kunnen omringen met een zwerm zonnepanelen. Zo'n bol vangt het licht op en straalt de restwarmte uit als infrarood. Daarom zoeken sommige sterrenkundigen naar sterren die vreemd veel infrarood en weinig gewoon licht geven. Een echte Dysonbol is nog nooit gevonden.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Een deeltje materie botst op zijn tegenhanger van antimaterie. Wat gebeurt er?",
        "opties": [
            "Ze verdwijnen allebei en worden pure energie",
            "Ze stoten elkaar af met een enorme magnetische kracht en vliegen uit elkaar",
            "Ze smelten samen tot een zwaarder atoom",
            "Ze ruilen hun lading en gaan elk in de omgekeerde richting verder",
        ],
        "antwoord": 0,
        "uitleg": r"Dat heet annihilatie. Een elektron en zijn antideeltje, het positron, hebben precies dezelfde massa maar een tegengestelde lading. Raken ze elkaar, dan wordt al hun massa omgezet in energie, volgens \(E = mc^2\), meestal als gammastraling. Ziekenhuizen gebruiken dat in een PET-scan: een licht radioactieve stof geeft positronen af, en de scanner vangt de straling op die vrijkomt als ze in je lichaam met elektronen botsen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Hoe noemen sterrenkundigen de straal waartoe je een voorwerp zou moeten samenpersen om er een zwart gat van te maken?",
        "opties": [
            "De Schwarzschild-straal",
            "De Hubble-constante",
            "De Planck-lengte",
            "De Chandrasekhar-grens",
        ],
        "antwoord": 0,
        "uitleg": r"Karl Schwarzschild rekende het in \(1916\) uit, vanuit een loopgraaf in de Eerste Wereldoorlog, enkele weken nadat Einstein zijn theorie had gepubliceerd. Persen je een massa samen binnen die straal, dan kan zelfs licht er niet meer uit. De straal bepaalt dus hoe groot de gebeurtenishorizon is. De Chandrasekhar-grens gaat over iets anders: hoe zwaar een witte dwerg kan worden voor hij instort.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Stel dat je de hele aarde zo hard samenperst dat ze een zwart gat wordt. Hoe groot is ze dan nog?",
        "opties": [
            "Zo groot als een knikker, nog geen twee centimeter breed",
            "Ongeveer zo groot als een voetbalstadion van honderd meter breed",
            "Ongeveer zo groot als de maan, die een kwart van de aarde meet",
            "Zo groot als een stofkorrel",
        ],
        "antwoord": 0,
        "uitleg": r"De Schwarzschild-straal van de aarde is zowat \(9\) millimeter, dus de hele planeet zou in een bolletje van nog geen twee centimeter breed passen. Voor de zon is dat ongeveer \(3\) kilometer. Geen van beide wordt ooit een zwart gat: daarvoor zijn ze veel te licht. Pas een ster van minstens twintig keer de zon kan aan het einde van haar leven zo hard ineenstorten.",
    },
    {
        "type": "meerkeuze",
        "vraag": r"In \(2017\) raakte bekend dat rond de rode dwergster TRAPPIST-1 iets bijzonders draait. Wat?",
        "opties": [
            "Zeven planeten zo groot als de aarde, waarvan enkele in de leefbare zone",
            "Een ring van ijs die breder is dan de baan van Neptunus rond onze zon",
            "Een tweede ster die er elke dag één keer rakelings langs scheert",
            "Een komeet die elk jaar terugkeert en dan een felle staart van goud krijgt",
        ],
        "antwoord": 0,
        "uitleg": r"Het systeem werd ontdekt door een team onder leiding van de Luikse sterrenkundige Michaël Gillon, met de kleine telescoop TRAPPIST in Chili, een Belgisch toestel. De naam is een knipoog naar de trappistenbieren. De zeven planeten staan zo dicht bij hun ster dat een jaar er maar enkele dagen duurt. Van op één planeet zou je de andere zien als manen aan de hemel.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Een neutronenster is wat er overblijft van een ontplofte reuzenster. Hoeveel zou één theelepel van dat materiaal op aarde wegen?",
        "opties": [
            "Ongeveer zoveel als een hele berg",
            "Ongeveer zoveel als een volle vrachtwagen met zand van tien ton",
            "Ongeveer zoveel als een theelepel lood, want metaal is het zwaarste wat er bestaat",
            "Niets, want het materiaal zou meteen verdampen zodra het de lucht raakt",
        ],
        "antwoord": 0,
        "uitleg": r"In een neutronenster is meer massa dan in de hele zon samengeperst in een bol van zo'n twintig kilometer breed, zo groot als een stad. De atomen zijn er helemaal ineengedrukt: er blijven bijna alleen neutronen over, tegen elkaar geplakt. Een theelepel weegt zo honderden miljoenen tonnen. Pulsars en magnetars zijn neutronensterren die heel snel draaien of een heel sterk magneetveld hebben.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Sterrenkundigen meten afstanden vaak in parsec. Wat is een parsec?",
        "opties": [
            "Een afstand van iets meer dan drie lichtjaar",
            "De tijd die het licht nodig heeft om van de zon naar Pluto te reizen",
            "Een eenheid om te meten hoeveel licht een ster per seconde uitstraalt",
            "De afstand van de aarde tot de zon",
        ],
        "antwoord": 0,
        "uitleg": r"De naam komt van parallax en seconde. Kijk je in januari en in juli naar een nabije ster, dan lijkt ze een heel klein beetje verschoven tegen de verre achtergrond, omdat de aarde intussen aan de andere kant van de zon staat. Een ster die precies één boogseconde verschuift, staat op één parsec, dat is ongeveer \(3{,}26\) lichtjaar. De afstand van de aarde tot de zon heet de astronomische eenheid.",
    },
    {
        "type": "meerkeuze",
        "vraag": r"Wat deed de Europese ruimtesonde Rosetta in \(2014\) als allereerste?",
        "opties": [
            "Ze zette een robotje neer op een komeet",
            "Ze dook door de hete buitenste laag van de zon en kwam er heelhuids weer uit",
            "Ze bracht een stukje van de planeet Mars terug naar de aarde",
            "Ze landde op de maan Titan",
        ],
        "antwoord": 0,
        "uitleg": r"Rosetta reisde tien jaar lang achter komeet 67P aan, een ijzige brok van vier kilometer die eruitziet als een badeend. In november \(2014\) liet ze het landertje Philae los. Dat stuiterde twee keer weg, want de harpoenen die het moesten vastzetten werkten niet, en belandde in de schaduw van een rots. Toch stuurde het nog metingen door voor de batterij leeg raakte.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Betelgeuze, de rode schouder van het sterrenbeeld Orion, krijgt veel aandacht van sterrenkundigen. Waarom?",
        "opties": [
            "Ze is een reuzenster die ooit als supernova zal ontploffen",
            "Ze is de enige ster aan de hemel die rond de aarde draait in plaats van rond het centrum",
            "Ze is de dichtstbijzijnde ster na de zon, op amper een paar lichtmaanden",
            "Ze is al ontploft, maar dat licht is onderweg en bereikt ons pas morgen",
        ],
        "antwoord": 0,
        "uitleg": r"Betelgeuze is een rode superreus, zo groot dat ze in ons zonnestelsel tot voorbij de baan van Mars zou reiken. Ze staat op zo'n \(550\) tot \(700\) lichtjaar. In \(2019\) werd ze plots een stuk zwakker, en sommigen hoopten op een ontploffing. Het bleek een stofwolk te zijn die ze zelf had uitgestoten. Ze ontploft wellicht pas binnen honderdduizend jaar, en dan zie je haar zelfs overdag.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Bij sommige zonsverduisteringen blijft er rond de maan een ring van zonlicht zichtbaar. Hoe komt dat?",
        "opties": [
            "De maan staat dan verder van de aarde en lijkt net te klein",
            "De zon is die dag net iets heter en haar licht straalt daardoor om de maan heen",
            "De maan is aan de randen doorzichtig",
            "De lucht rond de aarde buigt het licht zo sterk af dat het rond de maan kruipt",
        ],
        "antwoord": 0,
        "uitleg": "De maan draait niet in een perfecte cirkel rond de aarde, maar in een licht uitgerekte ellips. Staat ze tijdens een verduistering op haar verste punt, dan lijkt ze aan de hemel een beetje kleiner dan de zon. Ze dekt de zon dan niet helemaal af en je ziet een vurige ring. Dat heet een ringvormige zonsverduistering. Kijk er nooit zonder speciale bril naar.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Op aarde is een zonsondergang oranje en rood. Welke kleur heeft hij op Mars?",
        "opties": [
            "Blauwachtig",
            "Felgroen, door het ijzer in de bodem",
            "Ook oranje en rood, net zoals bij ons op aarde",
            "Helemaal zwart, want Mars heeft geen lucht die licht verstrooit",
        ],
        "antwoord": 0,
        "uitleg": r"Overdag is de hemel op Mars eerder roze-oranje door het fijne rode stof in de dunne lucht. Rond de ondergang werkt dat stof omgekeerd: het stuurt vooral het blauwe licht naar voren, in de richting van de zon. Zo krijg je een blauwe gloed rond de zakkende zon. De marsrobot Curiosity fotografeerde het in \(2015\).",
    },
    {
        "type": "meerkeuze",
        "vraag": "Wat probeert de vergelijking van Drake te schatten?",
        "opties": [
            "Hoeveel beschavingen in onze Melkweg met ons zouden kunnen praten",
            "Hoe lang onze zon nog zal schijnen",
            "Hoeveel brandstof een raket nodig heeft om de dichtste ster te bereiken",
            "Hoe snel het heelal vandaag uitdijt, gemeten in kilometer per seconde",
        ],
        "antwoord": 0,
        "uitleg": r"Frank Drake schreef ze in \(1961\) op een bord voor een vergadering. Ze vermenigvuldigt een rij getallen: hoeveel sterren er per jaar ontstaan, hoeveel planeten hebben, hoeveel daarvan leven dragen, hoeveel daarvan slim worden, hoe lang zo'n beschaving signalen uitzendt. Van de meeste factoren weten we het antwoord niet, dus de uitkomst kan één zijn of miljoenen. Ze dient vooral om goed na te denken over de vraag.",
    },
    {
        "type": "meerkeuze",
        "vraag": r"In \(2019\) verscheen de allereerste foto van een zwart gat. Wat zie je erop?",
        "opties": [
            "Een donkere schaduw met daarrond een gloeiende ring van heet gas",
            "Een zwart bolletje dat het licht van achterliggende sterren als een spiegel weerkaatst",
            "Een draaikolk van sterren die één voor één in een trechter verdwijnen",
            "Niets: de foto is helemaal zwart, want zo'n gat geeft nooit licht",
        ],
        "antwoord": 0,
        "uitleg": r"Het zwarte gat staat in het sterrenstelsel M87, op \(55\) miljoen lichtjaar. Om het te fotograferen, werkten acht radiotelescopen over de hele wereld samen, alsof het één telescoop zo groot als de aarde was. Het gat zelf zie je niet. Je ziet het gas dat er razendsnel omheen draait en gloeit, en in het midden de schaduw die het gat daarin maakt. In \(2022\) volgde een foto van het zwarte gat in het midden van onze eigen Melkweg.",
    },
    {
        "type": "meerkeuze",
        "vraag": "De Pilaren der Schepping zijn een beroemde foto van torenhoge wolken in de Adelaarsnevel. Wat gebeurt er in die wolken?",
        "opties": [
            "Er worden nieuwe sterren geboren",
            "Er ontploft voortdurend een ster, die telkens opnieuw opflakkert en uitdooft",
            "Er verdwijnt gas in een zwart gat dat er onzichtbaar middenin zit",
            "Er botsen twee sterrenstelsels",
        ],
        "antwoord": 0,
        "uitleg": r"De pilaren zijn wolken van gas en stof, elk een paar lichtjaar hoog. Waar het gas dicht genoeg samenklontert, trekt de zwaartekracht het samen tot het binnenin zo heet wordt dat waterstof begint te fuseren: een ster is geboren. Hubble fotografeerde ze in \(1995\), James Webb in \(2022\) opnieuw, in infrarood, waardoor je dwars door het stof de jonge sterren ziet.",
    },
    {
        "type": "waarofniet",
        "vraag": "Op Mercurius, de planeet die het dichtst bij de zon staat, ligt er ijs.",
        "antwoord": True,
        "uitleg": "Aan de polen van Mercurius liggen kraters waarvan de bodem nooit zonlicht krijgt, omdat de planeet haast rechtop draait. Daar blijft het altijd onder min honderdvijftig graden. De sonde Messenger vond er waterijs, op enkele honderden meters afstand van een oppervlak dat overdag vierhonderd graden haalt.",
    },
    {
        "type": "waarofniet",
        "vraag": "Saturnus is de enige planeet in ons zonnestelsel met ringen.",
        "antwoord": False,
        "uitleg": r"Ook Jupiter, Uranus en Neptunus hebben ringen, alleen zijn ze veel dunner en donkerder. Die van Saturnus bestaan uit ijs, en ijs weerkaatst zonlicht heel goed. Daarom zie je ze al met een kleine telescoop. De ringen van Uranus werden pas in \(1977\) ontdekt, toen een ster erachter een paar keer kort knipperde.",
    },
    {
        "type": "waarofniet",
        "vraag": "De zon bevat meer dan negenennegentig procent van alle massa in ons zonnestelsel.",
        "antwoord": True,
        "uitleg": "Het is zelfs ongeveer \\(99{,}8\\) procent. Alle planeten, manen, kometen en planetoïden samen zijn dus maar kruimels. Jupiter neemt het grootste deel van die kruimels voor zijn rekening: hij is zwaarder dan alle andere planeten bij elkaar.",
    },
    {
        "type": "waarofniet",
        "vraag": "Een astronaut die zonder ruimtepak in de lege ruimte terechtkomt, ontploft meteen.",
        "antwoord": False,
        "uitleg": r"Dat zie je in films, maar het klopt niet. Je huid en je bloedvaten zijn sterk genoeg om niet te barsten. Je zwelt wel wat op en je verliest na zo'n vijftien seconden het bewustzijn, omdat er geen zuurstof is. Na een tweetal minuten wordt het levensgevaarlijk. In \(1966\) liep een proefpersoon bij de NASA in een vacuümkamer een lek in zijn pak op en overleefde het, omdat de druk na een halve minuut terugkwam.",
    },
    {
        "type": "invultekst",
        "vraag": "Volgens de meest gebruikte afspraak begint de ruimte op een bepaalde hoogte boven de zeespiegel, de Kármánlijn. Hoeveel kilometer is dat? Geef een getal.",
        "antwoord": "100",
        "uitleg": r"Op \(100\) km is de lucht zo dun dat een vliegtuig er geen draagkracht meer vindt: het zou sneller moeten gaan dan een satelliet om in de lucht te blijven. De Hongaars-Amerikaanse ingenieur Theodore von Kármán rekende dat uit. Het is een afspraak en geen harde grens: de dampkring wordt geleidelijk ijler, en het ISS vliegt nog door een vleugje lucht op zo'n \(400\) km.",
    },
    {
        "type": "invultekst",
        "vraag": r"In \(1992\) vloog de eerste Belg de ruimte in, met de spaceshuttle Atlantis. Wat is zijn achternaam?",
        "antwoord": ["Frimout", "Frimoud"],
        "uitleg": r"Dirk Frimout uit Poperinge deed aan boord van de Atlantis negen dagen lang onderzoek naar de dampkring. Hij praatte vanuit de ruimte met koning Boudewijn. In \(2002\) en \(2006\) volgde Frank De Winne, die in \(2009\) als eerste Europeaan bevelhebber van het ISS werd.",
    },
]
