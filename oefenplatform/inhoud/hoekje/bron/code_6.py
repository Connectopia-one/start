# -*- coding: utf-8 -*-
"""🔭 Uitdagingshoek — Coderen en computers, deel 6: Kims reeks "Deel 5", aangevuld.

Van de tien codeervragen die Kim op 2 december 2026 gaf, stonden er vier
inhoudelijk al in deel 1 tot 5: versleutelen tegenover hashen, twee processen
die tegelijk een getal aanpassen (een race), machinaal leren en de grafische
kaart. Nieuw zijn de firewall, waarom programmeurs hexadecimaal schrijven, de
pointer, het zero-knowledge-bewijs, de rate limit en de buffer overflow, met
veertien eigen vragen erbij. De opties zijn herschreven zodat het juiste
antwoord niet telkens het langste is.
"""

VAK = "Coderen en computers"
BESTAND = "coderen-en-computers.json"
TITEL = "Wijzers, lekken en geheime bewijzen"
VOLGORDE = 6

VRAGEN = [
    {
        "type": "meerkeuze",
        "vraag": "Wat doet een firewall in een computernetwerk?",
        "opties": [
            "Hij laat verkeer door of houdt het tegen volgens vaste regels",
            "Hij koelt de processor af wanneer die tijdens het gamen te heet wordt",
            "Hij zoekt op de harde schijf naar virussen en verwijdert ze automatisch",
            "Hij maakt downloads sneller door grote bestanden eerst in stukjes te knippen",
        ],
        "antwoord": 0,
        "uitleg": "Een firewall staat als een portier tussen je computer of netwerk en de rest van het internet. Hij bekijkt elk pakketje dat binnen of buiten wil, en vergelijkt het met een lijst regels: van waar komt het, naar welke poort wil het, mag dat? Zo blokkeert hij pogingen van buitenaf om binnen te dringen. Een virusscanner doet iets anders: die zoekt kwaadaardige bestanden die al op je toestel staan.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Programmeurs schrijven getallen vaak hexadecimaal, met de tekens 0 tot 9 en A tot F, zoals in de kleurcode #FF5733. Waarom?",
        "opties": [
            "Eén teken staat precies voor vier bits",
            "Computers rekenen vanbinnen in het zestientallig stelsel, niet met nullen en enen",
            "Met letters erbij is een kleurcode moeilijker te raden voor hackers",
            "Een processor heeft zestien kernen",
        ],
        "antwoord": 0,
        "uitleg": r"Vier bits hebben \(2^4 = 16\) mogelijke standen, precies zoveel als er hexadecimale tekens zijn. Twee tekens vormen dus samen één byte van acht bits. In plaats van 11111111 schrijf je gewoon FF, en dat is veel makkelijker te lezen en over te typen. Vanbinnen rekent de computer nog altijd met nullen en enen: hexadecimaal is alleen een handige schrijfwijze voor mensen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "In programmeertalen zoals C bestaat er een pointer. Wat is dat?",
        "opties": [
            "Een variabele die een geheugenadres bewaart",
            "Het pijltje van de muis",
            "Een foutmelding die aanwijst op welke regel een typfout staat",
            "Een opdracht die het programma laat springen naar een andere functie",
        ],
        "antwoord": 0,
        "uitleg": "Het werkgeheugen is een lange rij genummerde vakjes. Een gewone variabele bevat een waarde, bijvoorbeeld 42. Een pointer bevat het nummer van het vakje waar die 42 ligt. Dat is handig om grote dingen door te geven zonder ze te kopiëren: je geeft gewoon het adres. Maar wie met het verkeerde adres verder werkt, schrijft in een vakje dat van iets anders is, en dan crasht het programma of erger.",
    },
    {
        "type": "meerkeuze",
        "vraag": "In de cryptografie bestaat er een zero-knowledge-bewijs. Wat kun je daarmee?",
        "opties": [
            "Bewijzen dat je een geheim kent, zonder het te verklappen",
            "Een wachtwoord zo versleutelen dat zelfs jijzelf het nooit meer kunt terugvinden",
            "Inloggen zonder wachtwoord",
            "Alle sporen van een bestand wissen zodat niemand weet dat het ooit bestond",
        ],
        "antwoord": 0,
        "uitleg": "Een bekend voorbeeld: een grot met een ronde gang die achteraan dicht zit met een geheime deur. Jij gaat binnen langs links of rechts, en ik roep van buiten langs welke kant je moet terugkomen. Ken je het wachtwoord van de deur, dan lukt dat altijd. Na twintig keer ben ik overtuigd, maar het wachtwoord heb ik nooit gehoord. Zo kun je bijvoorbeeld online bewijzen dat je ouder bent dan achttien zonder je geboortedatum te tonen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Een server stelt een rate limit in. Wat betekent dat?",
        "opties": [
            "Je mag maar een beperkt aantal verzoeken per minuut sturen",
            "Het scherm mag niet vaker verversen dan een bepaald aantal keer per seconde",
            "De server valt uit als hij te warm draait",
            "Je moet per opgevraagde pagina een klein bedrag betalen aan de eigenaar",
        ],
        "antwoord": 0,
        "uitleg": "Een app of programma dat gegevens van een dienst haalt, stuurt telkens een verzoek. Stuurt iemand er duizenden per seconde, per ongeluk of om de dienst plat te leggen, dan raakt de server overbelast. Daarom zegt hij: maximaal zoveel verzoeken per minuut. Wie erover gaat, krijgt een foutmelding en moet even wachten. Ook het aantal inlogpogingen wordt zo beperkt, zodat niemand eindeloos wachtwoorden kan proberen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Wat gebeurt er bij een buffer overflow?",
        "opties": [
            "Een programma schrijft meer gegevens in een geheugenvakje dan erin passen",
            "Een filmpje hapert omdat het internet te traag is om het nog bij te houden",
            "De prullenbak van de computer zit vol en kan niets meer opnemen",
            "Een printer krijgt te veel opdrachten tegelijk en drukt alles dubbel af",
        ],
        "antwoord": 0,
        "uitleg": "Een buffer is een stukje geheugen met een vaste grootte, bijvoorbeeld voor twintig letters. Controleert een programma niet hoe lang de invoer is, dan lopen letter eenentwintig en verder over in het geheugen ernaast. Dat kan het programma laten crashen. Erger: een slimme aanvaller kan de overloop zo kiezen dat er eigen code in terechtkomt, die de computer dan uitvoert. Daarom controleren moderne programmeertalen dat meestal zelf.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Waarom koos men in de morsecode net SOS als noodsignaal?",
        "opties": [
            "Het ritme van drie kort, drie lang, drie kort is makkelijk te herkennen",
            "Het is een afkorting van het Engelse Save Our Souls, wat red onze zielen betekent",
            "Het was de beginletter van het eerste schip dat ooit in nood seinde",
            "S en O zijn de enige letters die op elk soort zender verstaanbaar zijn",
        ],
        "antwoord": 0,
        "uitleg": "In morse is S drie korte tikken en O drie lange. SOS klinkt dus als ··· --- ···, een patroon dat je zelfs door veel ruis heen herkent en dat je ook met een zaklamp of door op een buis te kloppen kunt geven. Het werd in 1906 internationaal afgesproken. Save Our Souls is achteraf bedacht om het makkelijk te onthouden.",
    },
    {
        "type": "meerkeuze",
        "vraag": "In bijna elke programmeertaal heet het gegevenstype voor waar en onwaar een boolean. Naar wie is dat genoemd?",
        "opties": [
            "Naar de Engelse wiskundige George Boole",
            "Naar Alan Turing, die in zijn eerste ontwerpen een schakelaar Bool noemde",
            "Naar Ada Lovelace, die het woord gebruikte in haar notities over de rekenmachine",
            "Naar niemand: het komt van het Engelse woord boolean, dat ja of nee betekent",
        ],
        "antwoord": 0,
        "uitleg": r"George Boole schreef in \(1854\) een boek over hoe je redeneringen kunt uitrekenen alsof het sommen zijn, met alleen waar en onwaar en de bewerkingen EN, OF en NIET. Hij had geen idee dat er ooit computers zouden komen. Bijna honderd jaar later zag Claude Shannon dat elektrische schakelaars precies die rekenregels volgen. Elke chip is vandaag in feite Booles algebra in silicium.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Wat is een deepfake?",
        "opties": [
            "Een filmpje of geluid dat met AI nagemaakt is",
            "Een nepwebsite die op die van een bank lijkt en je wachtwoord probeert te stelen",
            "Een virus dat zich diep in het besturingssysteem verstopt en niet te vinden is",
            "Een sterk bewerkte foto met filters",
        ],
        "antwoord": 0,
        "uitleg": "Het woord komt van deep learning, een soort machinaal leren, en fake, nep. Een programma bekijkt duizenden beelden of opnames van iemand en leert zo een gezicht of stem namaken. Daarmee kun je iemand dingen laten zeggen die hij nooit zei. Let dus op bij een schokkend filmpje: wie heeft het verspreid, staat het ook op een betrouwbare nieuwssite? Een nepwebsite die je wachtwoord wil, heet phishing.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Wat is een zero-day-lek?",
        "opties": [
            "Een fout in software die de maker zelf nog niet kent",
            "Een programma dat op de eerste dag van elke maand al je bestanden wist",
            "Een lek dat na één dag vanzelf dichtgaat",
            "Een virus dat pas actief wordt als de klok van de computer op nul springt",
        ],
        "antwoord": 0,
        "uitleg": "Zero day betekent nul dagen: de maker heeft nul dagen gehad om het lek te dichten, omdat hij er nog niets van weet. Wie zo'n lek vindt, kan binnendringen terwijl er nog geen enkele update bestaat. Daarom zijn ze veel geld waard, voor criminelen maar ook voor geheime diensten. Bedrijven belonen onderzoekers die een lek eerst netjes bij hen melden. Zo'n beloning heet een bug bounty.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Wat is een botnet?",
        "opties": [
            "Een netwerk van besmette toestellen die samen bevelen uitvoeren",
            "Een website waar je met een chatbot over je huiswerk kunt praten",
            "Een vangnet in de cloud dat al je bestanden automatisch bewaart",
            "Een spel waarin robots tegen elkaar strijden om een netwerk te veroveren",
        ],
        "antwoord": 0,
        "uitleg": "Bot staat voor robot. Een aanvaller besmet duizenden of zelfs miljoenen computers, camera's of slimme lampen, vaak zonder dat de eigenaar iets merkt. Op één bevel sturen ze dan samen spam rond of bestoken ze tegelijk één website, tot die onder de drukte bezwijkt. Daarom is het belangrijk ook je slimme toestellen bij te werken en hun standaardwachtwoord te veranderen.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Een chatapp zegt dat je berichten end-to-end versleuteld zijn. Wat betekent dat?",
        "opties": [
            "Alleen jij en de ontvanger kunnen ze lezen, ook het bedrijf niet",
            "Het bericht wordt pas versleuteld als het bij de servers van de app aankomt",
            "Elk bericht wordt na het lezen automatisch van beide gsm's gewist",
            "Het bericht wordt van begin tot einde gecontroleerd op scheldwoorden",
        ],
        "antwoord": 0,
        "uitleg": "Bij gewone versleuteling, zoals het slotje bij https, is je bericht onderweg beveiligd, maar de server zelf kan het nog openen. Bij end-to-end gebeurt het versleutelen al op jouw gsm, en alleen de gsm van de ontvanger heeft de sleutel om het te openen. De servers zien enkel brabbeltaal. Ook de app-maker kan dus niet meelezen, zelfs niet als een rechter het vraagt.",
    },
    {
        "type": "meerkeuze",
        "vraag": "Waarom werkt het scherm van een gsm meestal niet als je dikke handschoenen aanhebt?",
        "opties": [
            "Het scherm voelt de kleine elektrische lading van je huid",
            "Het scherm meet de warmte van je vinger, en de handschoen houdt die tegen",
            "Het scherm reageert op druk, en de stof verdeelt die over een te grote plek",
            "De camera ziet je vinger niet",
        ],
        "antwoord": 0,
        "uitleg": "Onder het glas ligt een raster van fijne draadjes met een klein elektrisch veld. Je huid geleidt elektriciteit, dus waar je vinger het glas raakt, verandert dat veld een beetje. De gsm meet waar precies. Wol of leer geleidt niet, dus het scherm merkt niets. Speciale handschoenen hebben geleidende draad in de vingertoppen. Een worstje werkt trouwens ook.",
    },
    {
        "type": "meerkeuze",
        "vraag": r"Margaret Hamilton leidde in de jaren \(1960\) een team bij de NASA. Waarom is ze beroemd?",
        "opties": [
            "Ze schreef mee de software die de Apollo-astronauten op de maan bracht",
            "Ze ontwierp de eerste computermuis voor de bemanning van de Apollo-capsule",
            "Ze bedacht het binaire talstelsel waarmee alle computers vandaag rekenen",
            "Ze was de eerste vrouw die met een raket rond de aarde vloog",
        ],
        "antwoord": 0,
        "uitleg": r"Tijdens de landing van Apollo \(11\) in \(1969\) kreeg de boordcomputer te veel taken tegelijk en gaf hij alarm. Dankzij de manier waarop Hamiltons team de software had gebouwd, liet hij de minder dringende taken gewoon vallen en ging hij door met het belangrijkste: landen. Zij bedacht ook de term software engineering. Een beroemde foto toont haar naast een stapel uitgeprinte code die even hoog is als zijzelf.",
    },
    {
        "type": "waarofniet",
        "vraag": "De allereerste computermuis was gemaakt van hout.",
        "antwoord": True,
        "uitleg": r"Douglas Engelbart toonde hem in \(1968\): een houten blokje met één knop en twee wieltjes eronder, een horizontaal en een verticaal. Het snoer kwam er achteraan uit, als een staartje, en zo kwam het ding aan zijn naam. In dezelfde voorstelling liet Engelbart ook al vensters, links en videobellen zien.",
    },
    {
        "type": "waarofniet",
        "vraag": "Wifi is een afkorting van wireless fidelity.",
        "antwoord": False,
        "uitleg": "Wifi is een merknaam die een reclamebureau in 1999 bedacht, omdat de technische naam IEEE 802.11b niet echt bleef hangen. Het moest klinken als hifi, maar het betekent op zich niets. De uitleg wireless fidelity werd er achteraf bij verzonnen, en zelfs de makers zeggen dat ze klopt noch nodig is.",
    },
    {
        "type": "waarofniet",
        "vraag": "Een computer met een 64-bitsprocessor kan veel meer werkgeheugen gebruiken dan een met een 32-bitsprocessor.",
        "antwoord": True,
        "uitleg": r"Elk geheugenvakje heeft een adres. Met \(32\) bits kun je \(2^{32}\) adressen maken, goed voor zo'n vier gigabyte geheugen. Meer kon zo'n computer niet aanspreken. Met \(64\) bits is de grens zo hoog, miljarden keren meer, dat geen enkele computer vandaag er zelfs maar in de buurt komt.",
    },
    {
        "type": "waarofniet",
        "vraag": "Als je incognito surft, kan ook de school of je internetprovider niet zien welke sites je bezoekt.",
        "antwoord": False,
        "uitleg": "Incognito betekent alleen dat je eigen browser niets onthoudt: geen geschiedenis, geen cookies, geen ingevulde formulieren. Wie na jou op dezelfde computer werkt, ziet dus niet waar je was. Maar het netwerk van de school, je internetprovider en de websites zelf zien nog altijd dat jouw toestel langskwam.",
    },
    {
        "type": "invultekst",
        "vraag": "Het gewone getal 16 schrijf je hexadecimaal hoe?",
        "antwoord": "10",
        "uitleg": r"Hexadecimaal tel je 0, 1, ..., 9, A, B, C, D, E, F. Na F, dat is \(15\), zijn de tekens op en schuif je een plaats op, net zoals je in het gewone stelsel na 9 naar 10 gaat. Hexadecimaal betekent 10 dus één zestiental en nul eenheden, en dat is \(16\).",
    },
    {
        "type": "invultekst",
        "vraag": "Hoeveel is het hexadecimale getal 2A in gewone cijfers?",
        "antwoord": "42",
        "uitleg": r"De 2 staat op de plaats van de zestientallen, en A is \(10\). Dus \(2 \cdot 16 + 10 = 42\). Programmeurs vinden dat getal grappig: in het boek Het Transgalactisch Liftershandboek is 42 het antwoord op de ultieme vraag naar het leven, het heelal en alles.",
    },
]
