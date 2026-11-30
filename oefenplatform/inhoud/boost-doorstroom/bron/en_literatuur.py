# -*- coding: utf-8 -*-
"""De vragen voor "Literaire teksten analyseren: genres en stijlfiguren" (🚀 Boost doorstroom, Engels).

Uit de vakfiches Engels 1 en 2 van de richting moderne talen (2de graad,
2027): literaire teksten analyseren met literaire begrippen (genres,
personages, tijd, ruimte, thema, plot, vertelperspectief, vers, strofe,
refrein), stijlfiguren en rijm, en zinsontleding met de extra zinsdelen.
Die richting heeft zwaardere talenfiches; dit hoofdstuk vult het vak aan met
wat daar extra in staat. Alle voorbeeldzinnen zijn zelf geschreven, behalve
het bekende rijmpje over Peter Piper (traditioneel, publiek domein).

Deel 1 zijn de genres en de bouwstenen van een verhaal.
Deel 2 zijn de stijlfiguren, het rijm en de zinsdelen.
"""


def mk(vraag, opties, antwoord, uitleg):
    return dict(type="meerkeuze", vraag=vraag, opties=opties, antwoord=antwoord, uitleg=uitleg)


def won(vraag, antwoord, uitleg):
    return dict(type="waarofniet", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def inv(vraag, antwoord, uitleg):
    return dict(type="invultekst", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


DEEL1 = [
    mk("Welke van deze teksten is non-fictie?",
       ["an opinion piece", "a fairy tale", "a fable", "a detective story"], 0,
       "Een opiniestuk geeft een echte mening over de werkelijkheid. De andere zijn verzonnen verhalen."),
    mk("Wat is a fable?",
       ["een kort verhaal met dieren en een les", "een lang gedicht over een held",
        "een toneelstuk dat slecht afloopt", "een krantenartikel over de natuur"], 0,
       "In een fabel gedragen dieren zich als mensen, en het verhaal heeft een moraal."),
    inv("Hoe noem je een kortverhaal in het Engels? Twee woorden.", ["short story", "a short story"],
        "A short story. Een novel is een roman."),
    mk("Welke van deze zijn poëzievormen?",
       ["a limerick", "a ballad", "a novella", "a short story"], [0, 1],
       "Een novella en een short story zijn proza."),
    won("A limerick is usually a funny poem of five lines.", True,
        "Rijmschema aabba, met de grap in de laatste regel."),
    mk("Tot welk hoofdgenre behoren tragedy en comedy?",
       ["drama", "proza", "poëzie", "non-fictie"], 0,
       "Het zijn de twee grote subgenres van het toneel."),
    won("In a tragedy, the story usually ends happily for the main character.", False,
        "Een tragedie loopt slecht af. Een comedy eindigt meestal goed."),
    mk("Wat is a flashback?",
       ["een scène uit het verleden van het verhaal", "een sprong naar de toekomst van het verhaal",
        "een regel die in elke strofe terugkomt", "een onverwachte wending op het einde"], 0,
       "Het verhaal gaat even terug in de tijd."),
    inv("Hoe heet in het Engels een sprong vooruit in de tijd in een verhaal? Eén woord.",
        ["flashforward", "flash-forward", "a flashforward"],
        "Het tegenovergestelde van een flashback."),
    mk("Wat is the setting of a story?",
       ["de tijd en plaats van het verhaal", "de belangrijkste persoon in het verhaal",
        "de boodschap achter het verhaal", "de titel en de schrijver van het boek"], 0,
       "Tijd en ruimte samen."),
    won("The plot of a story is the same as its theme.", False,
        "De plot is wat er gebeurt. Het thema is waar het verhaal eigenlijk over gaat."),
    mk("Wat is a plot twist?",
       ["een onverwachte wending", "een rustig begin van het verhaal",
        "een herhaalde zin in een lied", "een lijst met alle personages"], 0,
       "Een wending die de lezer verrast en het verhaal een andere richting geeft."),
    mk("'I opened the door and saw my brother.' Welk vertelperspectief gebruikt deze zin?",
       ["een ik-verteller", "een hij-verteller", "een dialoog zonder verteller", "een verteller in de jij-vorm"], 0,
       "'I' vertelt zelf: first-person narrator."),
    mk("Wat is a stanza?",
       ["een strofe", "een versregel", "een refrein", "een rijmschema"], 0,
       "Een groep versregels die samen een blok vormen."),
    inv("Hoe heet in het Engels het stuk dat na elke strofe van een lied terugkomt? Eén woord.",
        ["chorus", "refrain", "the chorus"],
        "The chorus of refrain."),
    won("Een graphic novel kan je analyseren met dezelfde begrippen als een roman: personages, tijd, ruimte en thema.", True,
        "Ook een graphic novel, een strip of een film is een literaire tekst."),
    mk("Welke begrippen gebruik je om een verhaal te analyseren?",
       ["characters", "setting", "plot", "theme", "page number"], [0, 1, 2, 3],
       "Personages, tijd en ruimte, verhaallijn en thema. Het paginanummer zegt niets over het verhaal."),
    won("A novella is longer than a novel.", False,
        "Een novella is korter dan een roman en langer dan een kortverhaal."),
    mk("Wat is the theme of a story?",
       ["waar het verhaal eigenlijk over gaat", "de plaats waar alles gebeurt",
        "de naam van de hoofdpersoon", "het aantal hoofdstukken"], 0,
       "Bijvoorbeeld vriendschap, verraad of opgroeien."),
    mk("In een verhaal staat een rijke prins tegenover een arme bedelaar. Wat gebruikt de schrijver?",
       ["contrast", "een flashforward", "een refrein", "een enjambement"], 0,
       "Twee tegengestelden naast elkaar maken beide sterker zichtbaar."),
]

DEEL2 = [
    mk("'Her eyes were stars.' Welke stijlfiguur is dat?",
       ["een metafoor", "een vergelijking", "een overdrijving", "een alliteratie"], 0,
       "Er staat geen 'like' of 'as': de ogen zíjn sterren. Dat is een metafoor."),
    mk("'He ran like the wind.' Welke stijlfiguur is dat?",
       ["een vergelijking", "een metafoor", "een eufemisme", "een personificatie"], 0,
       "Met 'like' of 'as' is het een vergelijking (simile)."),
    mk("'The wind whispered through the trees.' Welke stijlfiguur is dat?",
       ["een personificatie", "een eufemisme", "een alliteratie", "een vergelijking"], 0,
       "De wind doet iets menselijks: fluisteren."),
    mk("'I've told you a million times!' Welke stijlfiguur is dat?",
       ["een overdrijving", "een metafoor", "een personificatie", "een eufemisme"], 0,
       "Niemand zegt iets echt een miljoen keer. Overdrijving (hyperbole)."),
    mk("'We had to let him go' in plaats van 'We fired him'. Welke stijlfiguur is dat?",
       ["een eufemisme", "een overdrijving", "een herhaling", "een vergelijking"], 0,
       "Een onaangename boodschap wordt verzacht."),
    inv("'Peter Piper picked a peck of pickled peppers.' Welke stijlfiguur hoor je? Eén woord.",
        ["alliteratie", "alliteration", "een alliteratie"],
        "Dezelfde beginmedeklinker, de p, keert telkens terug."),
    won("Assonantie is de herhaling van dezelfde klinkerklank in woorden dicht bij elkaar.", True,
        "Bijvoorbeeld de lange o in 'Go slow over the road'."),
    mk("Hoe heet het rijmschema aabb?",
       ["gepaard rijm", "gekruist rijm", "omarmend rijm", "binnenrijm"], 0,
       "Telkens twee regels na elkaar rijmen."),
    mk("Hoe heet het rijmschema abab?",
       ["gekruist rijm", "gepaard rijm", "omarmend rijm", "eindrijm zonder schema"], 0,
       "De rijmen wisselen elkaar af."),
    inv("Rijmschema abba heet ... rijm. Vul aan met één woord.",
        ["omarmend", "omarmend rijm", "omarmd"],
        "De buitenste regels omarmen de twee middelste."),
    mk("Wat is een enjambement?",
       ["een zin loopt door in de volgende versregel", "twee versregels eindigen op dezelfde klank",
        "elke strofe eindigt met hetzelfde woord", "een versregel begint met een hoofdletter"], 0,
       "De zin stopt niet aan het einde van de regel, maar loopt verder."),
    won("Binnenrijm is rijm tussen woorden binnen dezelfde versregel.", True,
        "Zoals 'the cat sat on the mat'. Eindrijm zit aan het einde van de regels."),
    mk("Welke stijlfiguren vergelijken twee dingen met elkaar?",
       ["een metafoor", "een vergelijking", "een eufemisme", "een alliteratie"], [0, 1],
       "Een vergelijking doet het met 'like' of 'as', een metafoor zonder."),
    won("Een herhaling heeft in een gedicht nooit een functie; het is altijd een fout.", False,
        "Herhaling benadrukt, zoals in 'Never, never, never give up.'"),
    mk("Waarom gebruikt een schrijver een eufemisme?",
       ["om iets onaangenaams zachter te zeggen", "om iets grappigs nog grappiger te maken",
        "om een zin te laten rijmen", "om een personage te beschrijven"], 0,
       "Zoals 'passed away' in plaats van 'died'."),
    mk("'She made him angry.' Welke functie heeft 'angry' in deze zin?",
       ["bepaling van gesteldheid", "lijdend voorwerp", "onderwerp", "meewerkend voorwerp"], 0,
       "Het zegt iets over 'him' door de handeling: object complement."),
    mk("'She is a teacher.' Welke functie heeft 'a teacher'?",
       ["naamwoordelijk deel van het gezegde", "lijdend voorwerp", "bijwoordelijke bepaling", "meewerkend voorwerp"], 0,
       "Na een koppelwerkwoord als 'is': subject complement."),
    won("In 'He waited for the bus' is 'for the bus' een voorzetselvoorwerp.", True,
        "'Wait for' hoort vast bij elkaar: prepositional object."),
    inv("Tot welke woordsoort behoort 'Ouch!'? Eén woord, in het Nederlands of het Engels.",
        ["tussenwerpsel", "interjection", "an interjection"],
        "Een tussenwerpsel drukt een gevoel of klank uit."),
    won("In 'Yesterday I saw a fox' is 'yesterday' het lijdend voorwerp.", False,
        "'Yesterday' is een bijwoordelijke bepaling van tijd. 'A fox' is het lijdend voorwerp."),
]
