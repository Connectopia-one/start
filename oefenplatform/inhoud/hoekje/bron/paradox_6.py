# -*- coding: utf-8 -*-
"""🔭 Uitdagingshoek — Paradoxen en weetjes, deel 6: Kims reeks "Deel 5", aangevuld.

Van de tien vragen die Kim op 2 december 2026 gaf, stonden er zes al in
deel 1 tot 5: de zandhoop, je eigen stem op een opname, het
Dunning-Krugereffect, de strepen van de zebra, honing die niet bederft en
metaal dat kouder aanvoelt. Nieuw zijn katten die geen zoet proeven, de Grote
Filter, placebo en nocebo en de paradox van de tolerantie, met zestien eigen
vragen erbij. De opties zijn herschreven zodat het juiste antwoord niet
telkens het langste is.
"""

VAK = "Paradoxen en weetjes"
BESTAND = "paradoxen-en-weetjes.json"
TITEL = "Filters, keutels en trucs van je brein"
VOLGORDE = 6

VRAGEN = [
    {
        "type": "meerkeuze",
        "vraag": "Katten, en ook leeuwen en tijgers, proeven geen zoet. Hoe komt dat?",
        "opties": [
            "Het gen voor de zoetsmaakpapil werkt bij hen niet meer",
            "Ze hebben helemaal geen smaakpapillen op hun tong, alleen geurcellen",
            "Suiker is giftig voor hen, dus hun tong blokkeert de smaak meteen",
            "Hun speeksel breekt suiker af nog voor die de tong kan raken",
        ],
        "antwoord": 0,
        "uitleg": "Om zoet te proeven heb je een smaakreceptor nodig die gebouwd wordt volgens twee genen. Bij alle katachtigen is een van die twee kapot door een oude mutatie. Voor strikte vleeseters was dat geen nadeel: in vlees zit nauwelijks suiker. Zoutig, zuur, bitter en vooral hartig, de smaak van vlees, proeven ze wel. Je kat die aan je ijsje likt, komt dus voor het vet.",
    },
    {
        "type": "meerkeuze",
        "vraag": "De Fermi-paradox vraagt waar alle buitenaardse beschavingen blijven. Wat bedoelt men in dat verband met de Grote Filter?",
        "opties": [
            "Een stap naar een ruimtevarende beschaving waar bijna niemand voorbij raakt",
            "Een stofwolk rond de Melkweg die alle signalen van andere beschavingen tegenhoudt",
            "Een filter op radiotelescopen die het lawaai van de aarde zelf wegfiltert",
            "Een afspraak tussen beschavingen om nooit contact te zoeken met jongere soorten",
        ],
        "antwoord": 0,
        "uitleg": "De econoom Robin Hanson bedacht het idee in 1996. Ergens tussen dode stoffen en een beschaving die andere sterren bereikt, zit misschien een heel moeilijke stap: het eerste leven, cellen met een kern, slimme soorten, of een beschaving die zichzelf niet vernietigt. Ligt die filter achter ons, dan zijn wij een grote uitzondering. Ligt hij nog voor ons, dan is dat minder geruststellend. Daarom hopen sommige onderzoekers stiekem dat er op Mars geen leven gevonden wordt.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Iedereen kent het placebo-effect. Wat is dan het nocebo-effect?",
        "opties": [
            "Je krijgt echte klachten omdat je verwacht dat iets schadelijk is",
            "Een medicijn werkt niet omdat je het op een lege maag hebt ingenomen",
            "Een pil zonder werkzame stof die je toch geneest, omdat je erin gelooft",
            "Je wordt immuun voor een medicijn als je het te lang gebruikt",
        ],
        "antwoord": 0,
        "uitleg": "Bij het placebo-effect voel je je beter door een nepmiddel, omdat je verwacht dat het helpt. Het nocebo-effect is de keerzijde. In proeven krijgen mensen die een suikerpil slikken soms toch hoofdpijn of misselijkheid, precies de bijwerkingen die op de bijsluiter stonden. Je verwachtingen sturen dus echt mee hoe je lichaam reageert. Daarom denken artsen goed na over hoe ze bijwerkingen uitleggen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Wat zegt de paradox van de tolerantie van de filosoof Karl Popper?",
        "opties": [
            "Wie onbeperkt verdraagzaam is, ook voor onverdraagzaamheid, verliest uiteindelijk zijn verdraagzaamheid",
            "Mensen worden vanzelf verdraagzamer naarmate ze ouder worden en meer van de wereld gezien hebben",
            "Je kunt nooit twee tegengestelde meningen tegelijk verdragen",
            "Een samenleving zonder regels wordt vanzelf de meest verdraagzame",
        ],
        "antwoord": 0,
        "uitleg": "Popper schreef het in 1945, net na de Tweede Wereldoorlog. Als een samenleving ook groepen vrij laat die met geweld iedereen willen onderdrukken die anders denkt, kunnen die groepen de macht grijpen en de verdraagzaamheid zelf afschaffen. Popper vond dat je zulke groepen eerst met argumenten moet bestrijden, en pas als ze weigeren te praten en geweld gebruiken, mag je ze tegenhouden.",
    },
    {
        "type": "meerkeuze",
        "vraag": "De leerkracht zegt: volgende week is er een overhoring, maar je weet vooraf niet welke dag. Een leerling redeneert dat dat onmogelijk is. Waarom?",
        "opties": [
            "Vrijdag kan niet, want dan weet je het donderdagavond al, en zo schrap je elke dag",
            "Een week heeft maar vijf schooldagen, dus is de kans op elke dag één op vijf",
            "Een leerkracht mag volgens de regels geen overhoring geven zonder ze aan te kondigen",
            "Als de overhoring een verrassing is, mag je ze niet meetellen voor je rapport",
        ],
        "antwoord": 0,
        "uitleg": "Is er donderdagavond nog geen overhoring geweest, dan moet het vrijdag zijn, en dan is het geen verrassing meer. Dus vrijdag valt weg. Maar dan is donderdag de laatste mogelijke dag, en die valt om dezelfde reden weg, en zo verder tot maandag. De leerling besluit: er komt geen overhoring. Woensdag is er een, en hij is helemaal verrast. Filosofen discussiëren al sinds de jaren 1940 over waar die redenering precies fout loopt.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Machines worden steeds zuiniger, en toch daalt het totale verbruik vaak niet. Hoe heet dat verschijnsel?",
        "opties": [
            "De Jevons-paradox",
            "De paradox van Olbers",
            "Het Mpemba-effect",
            "De wet van Moore",
        ],
        "antwoord": 0,
        "uitleg": "De Engelse econoom William Jevons merkte in 1865 op dat stoommachines veel zuiniger met steenkool omsprongen dan vroeger, maar dat Engeland toch steeds meer steenkool verbruikte. Omdat de machines goedkoper draaiden, gebruikte men ze voor steeds meer dingen. Hetzelfde zie je vandaag bij ledlampen: ze verbruiken weinig, dus hangen ze overal en blijven ze vaker branden.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Volgens de keuzeparadox maakt veel keuze je niet altijd gelukkiger. Waarom niet?",
        "opties": [
            "Je twijfelt langer en blijft daarna denken dat iets anders beter was",
            "Bij veel keuze zijn de producten in de winkel altijd van slechtere kwaliteit",
            "Winkels met veel keuze vragen altijd hogere prijzen",
            "Je hersenen kunnen maximaal drie opties tegelijk onthouden",
        ],
        "antwoord": 0,
        "uitleg": "De psycholoog Barry Schwartz beschreef het in 2004. Met twee soorten choco kies je snel. Met vijftig soorten moet je lang vergelijken, en na je keuze blijf je denken aan de negenenveertig die je liet liggen. Soms koop je daardoor zelfs niets. Een handige truc: kies iets dat goed genoeg is in plaats van het allerbeste te zoeken.",
    },
    {
        "type": "meerkeuze",
        "vraag": "De vriendschapsparadox zegt dat je vrienden gemiddeld meer vrienden hebben dan jij. Hoe kan dat, voor bijna iedereen?",
        "opties": [
            "Wie veel vrienden heeft, duikt in veel vriendenlijstjes op",
            "Mensen liegen meestal over hoeveel vrienden ze eigenlijk hebben",
            "Je kiest bewust vrienden uit die populairder zijn dan jijzelf",
            "Het klopt alleen op sociale media, in het echte leven nooit",
        ],
        "antwoord": 0,
        "uitleg": "De socioloog Scott Feld rekende het in 1991 uit. Iemand met honderd vrienden staat in het lijstje van honderd mensen. Iemand met twee vrienden maar in twee lijstjes. Als je dus naar de vrienden van iedereen kijkt, komen de populaire mensen veel vaker voor, en trekken zij het gemiddelde omhoog. Het is gewoon rekenen en zegt niets over hoe leuk jij bent.",
    },
    {
        "type": "meerkeuze",
        "vraag": "De hoorn van Gabriël is een wiskundige vorm die eindeloos lang doorloopt en steeds smaller wordt. Wat is er vreemd aan?",
        "opties": [
            "Je kunt hem vullen met verf, maar zijn binnenkant nooit helemaal schilderen",
            "Hij is aan de buitenkant een stuk langer dan aan de binnenkant, wat onmogelijk lijkt",
            "Hoe smaller hij wordt, hoe zwaarder hij weegt",
            "Wie erin blaast, hoort de toon pas na een oneindig lange tijd",
        ],
        "antwoord": 0,
        "uitleg": r"De Italiaanse wiskundige Evangelista Torricelli rekende in 1643 uit dat die hoorn een eindige inhoud heeft, precies \(\pi\) als je de juiste maten neemt, maar een oneindig grote oppervlakte. Je kunt hem dus met wat verf vullen, maar nooit genoeg verf hebben om de wand te bedekken. In het echt raakt de verf trouwens vast, want de hoorn wordt dunner dan een molecule.",
    },
    {
        "type": "meerkeuze",
        "vraag": "De wombat, een buideldier uit Australië, staat bekend om iets heel vreemds. Wat?",
        "opties": [
            "Zijn keutels zijn kubusvormig",
            "Hij slaapt rechtop op zijn staart, als een kangoeroe",
            "Hij heeft groen bloed door de eucalyptusbladeren die hij eet",
            "Hij kan zich met zijn achterpoten tien meter ver wegkatapulteren",
        ],
        "antwoord": 0,
        "uitleg": "Een wombat legt elke nacht tientallen keutels als blokjes, vaak op een steen of een stronk, om zijn gebied af te bakenen. Kubussen rollen niet weg. Onderzoekers ontdekten in 2018 hoe dat lukt: de darmwand is niet overal even stevig, waardoor de keutel vlakke kanten en hoeken krijgt. Daarvoor kregen ze een Ig Nobelprijs, de prijs voor onderzoek dat je eerst doet lachen en daarna doet nadenken.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Na een regenbui op een warme dag ruikt het buiten heel typisch. Waar komt die geur vooral vandaan?",
        "opties": [
            "Van een stof die bacteriën in de bodem maken",
            "Van het regenwater zelf, dat in de wolken naar zout gaat ruiken",
            "Van de bliksem, die de lucht in brand zet",
            "Van het asfalt, dat smelt als de koude regen erop valt",
        ],
        "antwoord": 0,
        "uitleg": "Die geur heet petrichor. Het grootste deel komt van geosmine, een stof die bodembacteriën maken. Als druppels op droge grond vallen, slingeren ze kleine luchtbelletjes met geosmine omhoog. Onze neus is er extreem gevoelig voor: we ruiken het al als er maar een paar druppels in een groot zwembad zouden zitten. Bij onweer komt er nog een frisse geur van ozon bij.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Water is levensnoodzakelijk, een diamant niet. Toch is een diamant veel duurder. Hoe verklaarde de econoom Adam Smith die paradox?",
        "opties": [
            "De prijs hangt af van hoe zeldzaam iets is, niet van hoe nuttig",
            "Diamanten zijn moeilijker te vervoeren, dus komen er hoge transportkosten bij",
            "Water is alleen goedkoop omdat de overheid het altijd gratis uitdeelt",
            "Diamanten houden eeuwig, water verdampt, en dat zit in de prijs",
        ],
        "antwoord": 0,
        "uitleg": "Smith beschreef het in 1776. Water is er meestal in overvloed, dus een extra liter is je weinig waard. Diamanten zijn zeldzaam, dus een extra steentje wel. Economen zeggen het zo: niet het totale nut telt voor de prijs, maar het nut van het volgende stuk. In de woestijn, zonder water, verandert dat meteen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Iemand valt op straat. Hoe meer mensen er staan te kijken, hoe kleiner de kans dat er iemand helpt. Hoe heet dat?",
        "opties": [
            "Het omstaanderseffect",
            "Het placebo-effect",
            "Het Dunning-Krugereffect",
            "Het Mandela-effect",
        ],
        "antwoord": 0,
        "uitleg": "De psychologen John Darley en Bibb Latané toonden het in 1968 met proeven. Alleen helpt bijna iedereen. In een groep denkt iedereen dat een ander wel zal ingrijpen, en kijkt men naar elkaar: niemand doet iets, dus zal het wel niet ernstig zijn. Wie het weet, kan het doorbreken. Wijs iemand aan: jij met de rode jas, bel jij de hulpdiensten?",
    },
    {
        "type": "meerkeuze",
        "vraag": "Veel mensen zijn zeker dat Pikachu een zwart puntje aan zijn staart heeft, terwijl dat nooit zo was. Hoe heet het als een grote groep hetzelfde verkeerd onthoudt?",
        "opties": [
            "Het Mandela-effect",
            "Het Mpemba-effect",
            "Het omstaanderseffect",
            "De paradox van Simpson",
        ],
        "antwoord": 0,
        "uitleg": "De naam komt van Fiona Broome, die in 2009 merkte dat veel mensen zich herinnerden dat Nelson Mandela in de jaren 1980 in de gevangenis gestorven was. Hij leefde nog tot 2013. Ons geheugen bewaart geen foto's maar bouwt elke herinnering opnieuw op, en vult gaten met wat logisch lijkt. Een gele staart die eindigt in zwart, past bij de zwarte oorpuntjes van Pikachu, dus het brein plakt het erbij.",
    },
    {
        "type": "waarofniet",
        "vraag": "Je gebruikt maar tien procent van je hersenen.",
        "antwoord": False,
        "uitleg": "Hersenscans tonen dat je in een gewone dag zowat alle delen van je hersenen gebruikt, al zijn ze niet allemaal tegelijk even actief. Je hersenen zijn maar twee procent van je gewicht, maar slorpen een vijfde van je energie op. Een lichaam zou nooit zoveel energie steken in iets dat voor negentig procent niets doet.",
    },
    {
        "type": "waarofniet",
        "vraag": "De Chinese Muur is vanuit de ruimte met het blote oog te zien.",
        "antwoord": False,
        "uitleg": "De muur is duizenden kilometers lang, maar meestal maar zes tot negen meter breed, en heeft dezelfde kleur als de grond eromheen. Van op het ISS, op zo'n 400 km hoogte, is dat zoals een haar zien op drie kilometer afstand. Astronauten zeggen dat ze hem niet zien. Wegen, luchthavens en steden 's nachts zie je wel.",
    },
    {
        "type": "waarofniet",
        "vraag": "Voor een plantkundige is een banaan een bes, en een aardbei niet.",
        "antwoord": True,
        "uitleg": "Een bes is in de plantkunde een vrucht die uit één vruchtbeginsel groeit, met de zaadjes in het vruchtvlees. Dat klopt voor bananen, tomaten en zelfs aubergines. Bij een aardbei zitten de echte vruchtjes aan de buitenkant: elk geel pitje is een vruchtje, en het rode vlees is opgezwollen bloembodem.",
    },
    {
        "type": "waarofniet",
        "vraag": "Je bent 's ochtends een beetje groter dan 's avonds.",
        "antwoord": True,
        "uitleg": "Tussen je wervels zitten zachte tussenwervelschijven. Overdag drukt je gewicht ze een beetje samen en verliezen ze wat vocht. 's Nachts, als je ligt, zuigen ze weer vocht op. Het verschil is ongeveer een centimeter. Astronauten worden om dezelfde reden enkele centimeters langer in de ruimte.",
    },
    {
        "type": "invultekst",
        "vraag": "Een bat en een bal kosten samen 1,10 euro. De bat kost precies 1 euro meer dan de bal. Hoeveel cent kost de bal?",
        "antwoord": ["5", "5 cent", "0,05"],
        "uitleg": r"Bijna iedereen roept eerst \(10\) cent. Maar dan kost de bat \(1{,}10\) euro en samen \(1{,}20\). Stel dat de bal \(x\) kost, dan kost de bat \(x + 1\), en samen is dat \(2x + 1 = 1{,}10\). Dus \(x = 0{,}05\) euro, \(5\) cent. Psychologen gebruiken deze vraag om te tonen hoe ons snelle denken soms een te makkelijk antwoord geeft voor het trage denken kan controleren.",
    },
    {
        "type": "invultekst",
        "vraag": "Op een vijver liggen waterlelies. Hun oppervlakte verdubbelt elke dag. Op dag 48 is de hele vijver bedekt. Op welke dag was de vijver half bedekt?",
        "antwoord": "47",
        "uitleg": "Elke dag verdubbelt het, dus de dag voor de vijver vol is, was hij half vol: dag 47. Veel mensen zeggen eerst 24. De vraag toont hoe verraderlijk verdubbelen is: op dag 43 is nog maar een dertigste van de vijver bedekt, en vijf dagen later is er geen plaats meer.",
    },
]
