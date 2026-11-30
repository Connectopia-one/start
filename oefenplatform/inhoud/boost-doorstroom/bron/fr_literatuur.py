# -*- coding: utf-8 -*-
"""De vragen voor "Literaire teksten analyseren: genres en stijlfiguren" (🚀 Boost doorstroom, Frans).

Uit de vakfiches Frans 1 en 2 van de richting moderne talen (2de graad,
2027): literaire teksten analyseren met literaire begrippen (genres,
personages, tijd, ruimte, thema, plot, vertelperspectief, vers, strofe,
refrein), stijlfiguren en rijm, en zinsontleding (sujet, COD, COI, attribut
du sujet, complément circonstanciel, interjections). Die richting heeft
zwaardere talenfiches; dit hoofdstuk vult het vak aan met wat daar extra in
staat. Alle voorbeeldzinnen zijn zelf geschreven, behalve de versregel van
Jean Racine uit Andromaque (1667, publiek domein).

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
    mk("Wat is un conte?",
       ["een sprookje of fantasieverhaal", "een lang gedicht over de natuur",
        "een toneelstuk dat slecht afloopt", "een krantenartikel met een mening"], 0,
       "Un conte de fées is een sprookje."),
    mk("Wat is une fable?",
       ["een kort verhaal met dieren en een les", "een roman over een echte koning",
        "een lied met een vast refrein", "een opiniestuk in een tijdschrift"], 0,
       "In een fabel spreken dieren als mensen, en er volgt een moraal."),
    inv("Hoe zeg je 'toneelstuk' in het Frans?", ["pièce de théâtre", "une pièce", "pièce"],
        "Une pièce de théâtre. Een tragédie of een comédie zijn twee soorten."),
    won("Une tragédie eindigt meestal goed voor de hoofdpersonages.", False,
        "Een tragedie loopt slecht af. Une comédie eindigt meestal goed."),
    mk("Welke van deze teksten is non-fictie?",
       ["un article d'opinion", "un conte", "une fable", "un roman policier"], 0,
       "Een opiniestuk gaat over de echte wereld. De andere teksten zijn verzonnen."),
    mk("Wat is un roman policier?",
       ["een detectiveroman", "een roman over de politiek",
        "een liefdesgedicht", "een stripverhaal voor kinderen"], 0,
       "Een speurder lost een misdaad op."),
    mk("Welke woorden horen bij een gedicht?",
       ["un vers", "une strophe", "une scène", "un chapitre"], [0, 1],
       "Une scène hoort bij toneel, un chapitre bij een roman."),
    inv("Hoe heet de Japanse dichtvorm van drie korte regels, ook in het Frans? Eén woord.",
        ["haïku", "haiku", "un haïku"],
        "Un haïku: drie regels, meestal met een beeld uit de natuur."),
    won("Un sonnet telt veertien verzen.", True,
        "Twee strofen van vier en twee strofen van drie verzen."),
    mk("Wat is le personnage principal?",
       ["het hoofdpersonage", "een nevenpersonage", "de verteller", "de schrijver"], 0,
       "Rond het hoofdpersonage draait het verhaal."),
    mk("« Dix ans plus tôt, elle habitait encore à Lyon. » Wat gebruikt de schrijver hier?",
       ["een flashback", "een flashforward", "een refrein", "een enjambement"], 0,
       "Het verhaal gaat terug in de tijd: tien jaar eerder."),
    won("Le narrateur is altijd dezelfde persoon als l'auteur.", False,
        "De verteller is een stem in het verhaal. De auteur heeft het boek geschreven."),
    mk("« Je suis entrée dans la classe et tout le monde s'est tu. » Welk vertelperspectief is dat?",
       ["een ik-verteller", "een hij-verteller", "een dialoog zonder verteller", "een verteller in de jij-vorm"], 0,
       "Je, de ik-figuur, vertelt zelf."),
    mk("Wat is le thème van een verhaal?",
       ["waar het verhaal eigenlijk over gaat", "de plaats waar alles gebeurt",
        "de naam van het hoofdpersonage", "het aantal hoofdstukken"], 0,
       "Bijvoorbeeld l'amitié, la jalousie of la liberté."),
    inv("Welk Frans woord betekent een onverwachte wending in een verhaal? Eén woord.",
        ["rebondissement", "un rebondissement"],
        "Un rebondissement geeft het verhaal een nieuwe richting."),
    won("Une bande dessinée kan je analyseren met dezelfde begrippen als een roman: personages, tijd, ruimte en thema.", True,
        "Ook een strip, een graphic novel of een film is een literaire tekst."),
    mk("Welke van deze teksten zijn proza?",
       ["un roman", "une nouvelle", "un conte", "un sonnet", "un roman policier"], [0, 1, 2, 4],
       "Un sonnet is poëzie, in verzen. De andere zijn verhalen in proza."),
    mk("Wat is le cadre van een verhaal?",
       ["de tijd en plaats waarin het speelt", "de kaft en de titel van het boek",
        "de boodschap van de schrijver", "de laatste zin van het verhaal"], 0,
       "Le cadre spatio-temporel: wanneer en waar."),
    won("Une comédie is een toneelstuk dat de toeschouwers vooral wil doen lachen.", True,
        "En het loopt meestal goed af."),
    mk("In een verhaal staat een lawaaierige stad tegenover een stil dorp. Wat gebruikt de schrijver?",
       ["contrast", "een flashback", "een refrein", "een eufemisme"], 0,
       "Twee tegengestelden naast elkaar maken beide sterker."),
]

DEEL2 = [
    mk("« Ma mère est un soleil. » Welke stijlfiguur is dat?",
       ["een metafoor", "een vergelijking", "een eufemisme", "een alliteratie"], 0,
       "Zonder 'comme': de moeder ís een zon."),
    mk("« Il est fort comme un lion. » Welke stijlfiguur is dat?",
       ["een vergelijking", "een metafoor", "een personificatie", "een overdrijving"], 0,
       "Met 'comme' is het une comparaison."),
    mk("« La ville dort sous la neige. » Welke stijlfiguur is dat?",
       ["een personificatie", "een vergelijking", "een eufemisme", "een alliteratie"], 0,
       "Een stad kan niet echt slapen. Ze krijgt iets menselijks."),
    mk("« J'ai attendu mille ans ! » Welke stijlfiguur is dat?",
       ["een overdrijving", "een metafoor", "een eufemisme", "een herhaling"], 0,
       "Une hyperbole: niemand wacht duizend jaar."),
    mk("« Il nous a quittés » in plaats van « il est mort ». Welke stijlfiguur is dat?",
       ["een eufemisme", "een overdrijving", "een vergelijking", "een personificatie"], 0,
       "Een harde boodschap wordt verzacht, zoals in « on l'a remercié » voor « on l'a renvoyé »."),
    inv("« Pour qui sont ces serpents qui sifflent sur vos têtes ? » (Racine). Welke stijlfiguur hoor je in de s-klanken? Eén woord.",
        ["alliteratie", "allitération", "een alliteratie"],
        "De s keert telkens terug en klinkt zelf als sissende slangen."),
    won("Assonantie is de herhaling van dezelfde medeklinker.", False,
        "Assonantie herhaalt een klinkerklank. Een herhaalde medeklinker is alliteratie."),
    mk("Wat zijn rimes plates?",
       ["gepaard rijm: aabb", "gekruist rijm: abab", "omarmend rijm: abba", "binnenrijm in één vers"], 0,
       "Twee verzen na elkaar rijmen telkens."),
    inv("Welk rijmschema hebben rimes embrassées? Schrijf het met vier letters.", ["abba", "ABBA"],
        "Omarmend rijm: de buitenste verzen omarmen de middelste."),
    won("Bij een enjambement loopt de zin door naar het volgende vers.", True,
        "De zin stopt niet aan het einde van de regel."),
    mk("Welke stijlfiguren werken met klank?",
       ["alliteratie", "assonantie", "metafoor", "eufemisme"], [0, 1],
       "Metafoor en eufemisme werken met betekenis, niet met klank."),
    mk("Waarom herhaalt een dichter een vers in elke strofe?",
       ["om iets te benadrukken", "omdat het gedicht anders niet rijmt",
        "om de lezer te verwarren", "omdat een sonnet dat verplicht"], 0,
       "Zo'n refrein blijft hangen en geeft het gedicht ritme."),
    won("Een eufemisme maakt een harde boodschap nog harder.", False,
        "Een eufemisme verzacht net."),
    mk("Welk effect heeft een overdrijving meestal?",
       ["ze maakt iets sterker of grappiger", "ze maakt een zin korter en zakelijker",
        "ze verbergt de mening van de schrijver", "ze zorgt voor rijm aan het einde"], 0,
       "Wie overdrijft, wil iets in de verf zetten."),
    mk("« Marie lit un livre. » Welke functie heeft « un livre »?",
       ["COD", "COI", "sujet", "attribut du sujet"], 0,
       "Complément d'objet direct: wat leest Marie? Un livre."),
    mk("« Il parle à sa mère. » Welke functie heeft « à sa mère »?",
       ["COI", "COD", "sujet", "complément circonstanciel"], 0,
       "Complément d'objet indirect, met het voorzetsel à."),
    mk("« Elle est contente. » Welke functie heeft « contente »?",
       ["attribut du sujet", "COD", "COI", "complément circonstanciel"], 0,
       "Na het koppelwerkwoord être zegt het iets over het onderwerp."),
    won("In « Demain, nous partons à Paris » zijn « demain » en « à Paris » compléments circonstanciels.", True,
        "Bijwoordelijke bepalingen van tijd en plaats."),
    inv("Hoe noem je in het Frans een woord als « Ouf ! » of « Aïe ! »? Eén woord.",
        ["interjection", "une interjection", "tussenwerpsel"],
        "Une interjection drukt een gevoel of een klank uit."),
    mk("Welke woordsoorten staan in « Hélas, il pleut. »?",
       ["une interjection", "un pronom", "un verbe", "un adjectif"], [0, 1, 2],
       "Hélas is een tussenwerpsel, il een voornaamwoord, pleut een werkwoord. Er staat geen bijvoeglijk naamwoord."),
]
