# -*- coding: utf-8 -*-
"""De vragen voor "Taalfamilies, taalhandelingen en literatuur in context" (🚀 Boost doorstroom, Nederlands).

Uit de vakfiche Nederlands 1 van de richting moderne talen (2de graad, 2027):
taalbeschouwing (taalverwantschap, pragmatiek, taalsystematiek) en de
literaire competentie (literatuur in zijn socioculturele context, adaptaties,
relevantie). Die richting heeft zwaardere talenfiches; dit hoofdstuk vult het
vak aan met wat daar extra in staat. Ook voor andere richtingen nuttig.

Deel 1 is taalverwantschap en het taalsysteem.
Deel 2 is taalhandelingen en literatuur in context.
"""


def mk(vraag, opties, antwoord, uitleg):
    return dict(type="meerkeuze", vraag=vraag, opties=opties, antwoord=antwoord, uitleg=uitleg)


def won(vraag, antwoord, uitleg):
    return dict(type="waarofniet", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def inv(vraag, antwoord, uitleg):
    return dict(type="invultekst", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


DEEL1 = [
    mk("Tot welke taalfamilie behoort het Nederlands?",
       ["de Germaanse talen", "de Romaanse talen", "de Slavische talen", "de Keltische talen"], 0,
       "Het Nederlands is familie van het Engels, het Duits, het Fries en de Scandinavische talen."),
    mk("Welke van deze talen zijn Germaanse talen?",
       ["het Zweeds", "het Afrikaans", "het Roemeens", "het IJslands", "het Portugees"], [0, 1, 3],
       "Roemeens en Portugees zijn Romaanse talen."),
    mk("Welke van deze talen is een Romaanse taal?",
       ["het Roemeens", "het Noors", "het Oekraïens", "het Bretoens"], 0,
       "Noors is Germaans, Oekraïens Slavisch en Bretoens Keltisch."),
    won("Het Iers en het Welsh zijn Keltische talen.", True,
        "Ook het Schots-Gaelisch en het Bretoens horen bij de Keltische talen."),
    won("Het Russisch en het Pools behoren tot de Germaanse talen.", False,
        "Het zijn Slavische talen, net als het Oekraïens en het Servo-Kroatisch."),
    inv("Uit welke taal zijn de Romaanse talen ontstaan? Eén woord.", ["Latijn", "het Latijn", "Volkslatijn"],
        "Het Frans, het Italiaans, het Spaans, het Portugees en het Roemeens groeiden uit het Latijn."),
    mk("huis – house – Haus – maison. Welk woord komt uit een andere taalfamilie dan de rest?",
       ["maison", "house", "Haus", "huis"], 0,
       "Maison is Frans, een Romaanse taal. De andere drie zijn Germaans en lijken duidelijk op elkaar."),
    mk("Wat bedoelen we met een lexicale gelijkenis tussen twee talen?",
       ["woorden lijken in vorm en betekenis op elkaar", "zinnen hebben dezelfde woordvolgorde",
        "alle klinkers klinken in beide talen gelijk", "beide talen gebruiken dezelfde lidwoorden"], 0,
       "Lexicaal gaat over de woordenschat, zoals water, Wasser en water."),
    mk("Waar staan de letters S, V en O voor in de termen SVO-taal en SOV-taal?",
       ["subject, verb, object", "spelling, verbuiging, opbouw", "stam, vervoeging, ontkenning", "streek, variëteit, oorsprong"], 0,
       "Onderwerp, werkwoord en voorwerp. De volgorde van die drie verschilt per taal."),
    mk("In welke Nederlandse zin staat het werkwoord achter het voorwerp, zoals in een SOV-taal?",
       ["... omdat ik een boek lees.", "Ik lees een boek.", "Lees jij een boek?", "Lees eerst dat boek uit!"], 0,
       "In een Nederlandse bijzin schuift het werkwoord naar achteren. In een hoofdzin staat het vooraan."),
    won("In een Engelse bijzin schuift het werkwoord, net als in het Nederlands, naar het einde van de zin.", False,
        "Engels is een SVO-taal: '... because I read a book.' Het werkwoord blijft voor het voorwerp staan."),
    mk("Welke medeklinkers zijn stemhebbend?",
       ["b", "d", "p", "t", "z"], [0, 1, 4],
       "Bij b, d en z trillen je stembanden. P en t zijn stemloos."),
    inv("Hoe noem je een medeklinker waarbij je stembanden niet trillen, zoals de p en de t? Eén woord.",
        ["stemloos", "stemloze", "stemloze medeklinker"],
        "Stemloos. Leg je hand op je keel: bij een v voel je trilling, bij een f niet."),
    won("Bij een stemhebbende medeklinker trillen je stembanden.", True,
        "Daarom voel je bij de v, de z en de d een zoem in je keel."),
    mk("Wat bedoelen we met articulatie?",
       ["hoe je klanken vormt met tong en lippen", "hoe je een tekst in alinea's verdeelt",
        "hoeveel lettergrepen een woord telt", "in welke volgorde de woorden staan"], 0,
       "Wie duidelijk articuleert, vormt elke klank goed met mond, tong, tanden en lippen."),
    mk("Welk werkwoord is overgankelijk?",
       ["geven", "slapen", "lachen", "vallen"], 0,
       "Een overgankelijk werkwoord kan een lijdend voorwerp krijgen: iemand iets geven."),
    won("'Slapen' is een onovergankelijk werkwoord: je kan er geen lijdend voorwerp bij zetten.", True,
        "Je kan niet 'iets slapen'. Daarom heet het onovergankelijk."),
    inv("'De jongen die ik gisteren zag, woont hier.' Naar welk woord verwijst 'die'? Eén woord.",
        ["jongen", "de jongen"],
        "'Die' verwijst naar 'jongen'. Dat woord is het antecedent van de betrekkelijke bijzin."),
    mk("Hoe noem je het woord waarnaar een betrekkelijk voornaamwoord verwijst?",
       ["het antecedent", "de persoonsvorm", "het onderwerp", "de bijzin"], 0,
       "In 'het boek dat ik lees' is 'boek' het antecedent van 'dat'."),
    won("In het Engels krijgt elk zelfstandig naamwoord, net als in het Nederlands, een de- of een het-lidwoord.", False,
        "Het Engels heeft maar één bepaald lidwoord, 'the'. Het Nederlands kent de en het, en ook mannelijk, vrouwelijk en onzijdig."),
]

DEEL2 = [
    mk("Je zegt 'Wat is het hier koud!' omdat je wil dat iemand het raam sluit. Wat voor taalhandeling is dat?",
       ["een indirecte taalhandeling", "een directe taalhandeling", "een retorische stijlfiguur", "een zakelijke mededeling"], 0,
       "Je verzoek klinkt als een mededeling. De ander moet zelf begrijpen wat je bedoelt."),
    mk("Welke zin is een directe taalhandeling om het raam te laten sluiten?",
       ["Doe het raam dicht.", "Het tocht hier wel.", "Brr, wat is het fris.", "Staat het raam nog open?"], 0,
       "Een bevel zegt rechtstreeks wat je wil. De andere zinnen laten het raden."),
    mk("Welke aspecten van een boodschap onderscheiden we?",
       ["zakelijk", "expressief", "relationeel", "appellerend", "grammaticaal"], [0, 1, 2, 3],
       "Zakelijk is de inhoud, expressief het gevoel van de zender, relationeel de verhouding en appellerend wat je van de ander wil."),
    inv("Welk aspect van een boodschap gaat over wat de zender wil dat de ontvanger doet? Eén woord.",
        ["appellerend", "het appellerende", "appellerende"],
        "Appelleren is een beroep doen op iemand."),
    mk("Waarover gaat het relationele aspect van een boodschap?",
       ["de verhouding tussen zender en ontvanger", "de feitelijke inhoud van de boodschap",
        "het kanaal waarlangs de boodschap gaat", "de taal waarin de boodschap staat"], 0,
       "Tegen je directeur spreek je anders dan tegen je beste vriend."),
    won("Een indirecte taalhandeling kan verkeerd begrepen worden.", True,
        "Wie 'Wat is het hier koud!' hoort, kan denken dat je gewoon over het weer praat."),
    won("Een directe taalhandeling is altijd de beleefdste keuze.", False,
        "Een bevel kan bot overkomen. Vaak is een indirecte vraag vriendelijker."),
    mk("Wanneer is communicatie geslaagd?",
       ["als het effect overeenkomt met het doel", "als de zender veel woorden gebruikt",
        "als de ontvanger niets terugzegt", "als de boodschap in standaardtaal staat"], 0,
       "Bereikt je boodschap wat je wilde bereiken? Dan is ze geslaagd."),
    mk("Welke van deze zijn taalhandelingen?",
       ["beloven", "waarschuwen", "je verontschuldigen", "onderstrepen"], [0, 1, 2],
       "Met taal doe je iets: beloven, waarschuwen, groeten, bedanken. Onderstrepen doe je met een pen."),
    won("'Zou je misschien even willen helpen?' is een verzoek dat als vraag geformuleerd is.", True,
        "Een indirecte taalhandeling: je vraagt of de ander wil, maar je bedoelt 'help me'."),
    mk("Waarom kwamen schrijvers in de romantiek op voor hun eigen taal en cultuur?",
       ["onder invloed van het nationalisme", "omdat de drukpers nog niet bestond",
        "omdat Latijn verplicht werd op school", "door de opkomst van de film"], 0,
       "Gebeurtenissen in de maatschappij en de politiek beïnvloeden hoe een werk gemaakt wordt."),
    mk("Waartegen reageerde het realisme?",
       ["tegen emotie en fantasie in de romantiek", "tegen de ridderverhalen uit de oudheid",
        "tegen het schrijven in de volkstaal", "tegen de opkomst van poëzie op de radio"], 0,
       "Realisten wilden de werkelijkheid tonen zoals ze is."),
    won("Gebeurtenissen in de politiek en de maatschappij kunnen beïnvloeden hoe een literair werk gemaakt wordt.", True,
        "Daarom leg je verbanden tussen een tekst en zijn socioculturele context."),
    inv("Hoe noem je een bewerking van een boek tot een film, een theatervoorstelling of een musical? Eén woord.",
        ["adaptatie", "een adaptatie", "bewerking"],
        "Een adaptatie. Je kan ze vergelijken met het origineel."),
    mk("Wat kan je vergelijken tussen een roman en de verfilming ervan?",
       ["welke verhaallijnen weggelaten zijn", "hoe het vertelperspectief getoond wordt",
        "hoe de ruimte in beeld komt", "het lettertype van de roman"], [0, 1, 2],
       "Een film moet kiezen: wat blijft, wat valt weg, en hoe toon je wat de verteller denkt?"),
    won("Een verfilming moet het boek scène per scène volgen, anders is het geen adaptatie.", False,
        "Een adaptatie mag keuzes maken. Juist die keuzes kan je bespreken."),
    mk("Je verbindt de gedachten van een personage met de tijd waarin het verhaal speelt. Wat doe je dan?",
       ["je legt een verband met de tijd", "je bepaalt het rijmschema van het werk",
        "je telt de alinea's van elk hoofdstuk", "je zoekt het moeilijkste woord op"], 0,
       "Een personage uit de negentiende eeuw denkt anders dan jij, en dat zegt iets over die tijd."),
    won("Een tekst uit de middeleeuwen kan nog relevant zijn voor jouw leefwereld.", True,
        "Thema's als liefde, macht of bedrog blijven herkenbaar. Je legt uit in welke mate."),
    mk("Wat hoort typisch bij de middeleeuwse literatuur?",
       ["ridderromans en abele spelen", "vrije verzen zonder rijm",
        "romans over fabrieksarbeiders", "graphic novels in kleur"], 0,
       "Ridderverhalen en de eerste toneelstukken in de volkstaal zijn typisch middeleeuws."),
    won("In het realisme staan dromen en fantasiewerelden centraal.", False,
        "Dat past bij de romantiek. Het realisme beschrijft het gewone leven zo getrouw mogelijk."),
]
