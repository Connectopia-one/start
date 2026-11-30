# -*- coding: utf-8 -*-
"""Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief (🌍 Beyond doorstroom, Frans).

Uit de vakfiches Frans 1 en 2 van de richtingen moderne talen en
Latijn-moderne talen (3de graad, 2027): literaire genres (ook science
fiction, historische roman, fantasy, chanson, slam en rap), stijlfiguren (ook
anafoor, metonymie, paradox, retorische vraag, woordspeling), rijm,
protagonist en antagonist, gelaagdheid, ik-verteller en personele verteller,
en literatuurbeleving (relevantie, denkkaders, fictie en realiteit,
recensenten). Die richtingen hebben zwaardere talenfiches; dit hoofdstuk vult
het vak aan naast "Literaire teksten en literatuurbeleving". Alle
voorbeeldzinnen zijn zelf geschreven.

Deel 1 zijn de genres, de personages en het vertelperspectief.
Deel 2 zijn de stijlfiguren en het rijm.
"""


def mk(vraag, opties, antwoord, uitleg):
    return dict(type="meerkeuze", vraag=vraag, opties=opties, antwoord=antwoord, uitleg=uitleg)


def won(vraag, antwoord, uitleg):
    return dict(type="waarofniet", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def inv(vraag, antwoord, uitleg):
    return dict(type="invultekst", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


DEEL1 = [
    mk("Wat is un roman historique?",
       ["een verzonnen verhaal in een echte periode", "een schoolboek over de geschiedenis",
        "een verslag van een echte veldslag", "een dagboek van een bekende koning"], 0,
       "De personages kunnen verzonnen zijn, de tijd en de achtergrond zijn echt."),
    mk("Welke van deze zijn fictiegenres?",
       ["le roman historique", "la science-fiction", "la fantasy", "l'article de presse"], [0, 1, 2],
       "Een krantenartikel is non-fictie."),
    inv("Hoe heet in het Frans het personage dat de hoofdpersoon tegenwerkt? Eén woord.",
        ["antagoniste", "l'antagoniste", "un antagoniste"],
        "Le protagoniste is de hoofdpersoon, l'antagoniste de tegenspeler."),
    won("Le protagoniste is het hoofdpersonage van een verhaal.", True,
        "Rond de protagonist draait het verhaal."),
    mk("Wat is le slam?",
       ["poëzie die je voordraagt voor publiek", "een gedicht van precies veertien verzen",
        "een toneelstuk dat goed afloopt", "een verhaal met dieren en een moraal"], 0,
       "Slameurs brengen hun tekst live, met ritme en klank, zonder muziek."),
    won("Rap en chanson tellen niet als literaire teksten, omdat ze gezongen worden.", False,
        "Ook liedteksten, slam en rap kan je analyseren met rijm, beelden en stijlfiguren."),
    mk("« Il pensait qu'elle ne viendrait plus. Pourtant, il attendait. » Welk vertelperspectief is dat?",
       ["een personele verteller", "een ik-verteller", "een dialoog", "een verteller in de jij-vorm"], 0,
       "Derde persoon, en je kent enkel wat 'il' denkt."),
    mk("Wat doet een personele verteller?",
       ["vertelt in de hij-vorm vanuit één personage", "vertelt in de ik-vorm over zichzelf",
        "spreekt de lezer aan met vous", "vertelt enkel feiten zonder gedachten"], 0,
       "Je kijkt mee door de ogen van één personage, in de derde persoon."),
    won("Bij een ik-verteller weet je enkel wat dat personage weet en voelt.", True,
        "Daarom kan een ik-verteller je ook op een dwaalspoor zetten."),
    inv("Welk Frans woord betekent 'verteller'? Eén woord.",
        ["narrateur", "le narrateur", "narratrice"],
        "Le narrateur of la narratrice. Niet te verwarren met l'auteur."),
    mk("Wat bedoelt men met gelaagdheid (plusieurs niveaux de lecture)?",
       ["de tekst heeft meer dan één betekenislaag", "de tekst staat in verschillende talen",
        "de tekst heeft veel moeilijke woorden", "de tekst bestaat uit korte strofen"], 0,
       "Een verhaal over een dier kan ook iets zeggen over mensen of macht."),
    mk("Wat is un rebondissement?",
       ["een onverwachte wending", "een sprong terug in de tijd",
        "een rustig slot van het verhaal", "een lijst met de personages"], 0,
       "Een wending die de lezer verrast."),
    won("Bij literatuurbeleving mag je enkel zeggen of je een boek mooi vond.", False,
        "Je bespreekt ook de relevantie, de denkkaders en het verschil tussen fictie en realiteit."),
    mk("Welke vragen helpen je om een literaire tekst te bespreken?",
       ["Wat zegt de tekst over onze samenleving?", "Hoe verschilt het verhaal van de realiteit?",
        "Ben ik het eens met de recensent?", "Welke denkkaders stelt de tekst in vraag?", "Hoe zwaar weegt het boek?"],
       [0, 1, 2, 3],
       "Het gewicht van het boek zegt niets over de inhoud."),
    mk("« Des années plus tard, il comprendrait enfin. » Wat gebruikt de schrijver hier?",
       ["een flashforward", "een flashback", "een anafoor", "een refrein"], 0,
       "De verteller springt vooruit naar wat later zal gebeuren."),
    won("Le cadre van een verhaal is de tijd en de plaats waarin het zich afspeelt.", True,
        "Wanneer en waar: de ruimte en de tijd."),
    mk("Wat is une critique van een boek?",
       ["een recensie met een onderbouwd oordeel", "een samenvatting van elk hoofdstuk",
        "een lijst met moeilijke woorden", "een tekening op de kaft"], 0,
       "Un critique schrijft une critique."),
    won("Een recensent heeft altijd gelijk over een boek.", False,
        "Je mag het oneens zijn, als je je mening met de tekst onderbouwt."),
    mk("Wat is le thème van een verhaal?",
       ["waar het verhaal eigenlijk over gaat", "de plaats waar alles gebeurt",
        "de eerste zin van het boek", "de naam van de uitgeverij"], 0,
       "Bijvoorbeeld la liberté, l'exil of la trahison."),
    mk("Een roman speelt in een wereld met magie, draken en betoverde wouden. Welk genre is dat?",
       ["la fantasy", "le roman historique", "le roman policier", "l'autobiographie"], 0,
       "Fantasy speelt in een verzonnen wereld waar magie bestaat."),
]

DEEL2 = [
    mk("« On va boire un verre ? » Welke stijlfiguur zit hierin?",
       ["een metonymie", "een paradox", "een anafoor", "een eufemisme"], 0,
       "Je drinkt niet het glas, maar wat erin zit: de houder staat voor de inhoud."),
    mk("« Plus je le connais, moins je le comprends. » Welke stijlfiguur is dat?",
       ["een paradox", "een metonymie", "een vergelijking", "een eufemisme"], 0,
       "Het lijkt tegenstrijdig, maar er zit iets waars in."),
    mk("« Il faut lire. Il faut rêver. Il faut vivre. » Welke stijlfiguur is dat?",
       ["une anaphore", "une allitération", "une métonymie", "un euphémisme"], 0,
       "Dezelfde woorden keren terug aan het begin van elke zin."),
    mk("« Qui n'a jamais rêvé de voler ? » Welke stijlfiguur is dat?",
       ["een retorische vraag", "een paradox", "een metonymie", "een anafoor"], 0,
       "Er wordt geen antwoord verwacht."),
    mk("« Le temps passe, mais le thym reste. » Welke stijlfiguur is dat?",
       ["een woordspeling", "een overdrijving", "een anafoor", "een metonymie"], 0,
       "Temps en thym klinken hetzelfde: een spel met de klank."),
    inv("Hoe zeg je 'woordspeling' in het Frans? Drie woorden.",
        ["jeu de mots", "calembour", "un calembour"],
        "Un jeu de mots, ook un calembour."),
    won("« Elle a une volonté de fer » is een metafoor.", True,
        "Zonder 'comme': haar wil ís van ijzer."),
    won("Een anafoor herhaalt een woord aan het einde van elke zin.", False,
        "Een anafoor herhaalt aan het begin van de zinnen of verzen."),
    mk("« Il est rapide comme l'éclair. » Welke stijlfiguur is dat?",
       ["een vergelijking", "een metafoor", "een metonymie", "een anafoor"], 0,
       "Met 'comme' is het une comparaison."),
    mk("« Le vent hurlait et mille arbres pleuraient. » Welke stijlfiguren zitten erin?",
       ["een personificatie", "een overdrijving", "een eufemisme", "een woordspeling"], [0, 1],
       "De wind huilt en de bomen wenen als mensen, en 'mille arbres' is overdreven."),
    mk("Wat is une rime intérieure?",
       ["rijm binnen één vers", "rijm aan het einde van twee verzen",
        "rijm volgens het schema abab", "een vers zonder rijm"], 0,
       "Binnenrijm: twee woorden in hetzelfde vers rijmen."),
    mk("Welk rijmschema hebben rimes croisées?",
       ["abab", "aabb", "abba", "aaaa"], 0,
       "Gekruist rijm: de rijmen wisselen elkaar af."),
    won("Een retorische vraag verwacht een echt antwoord van de lezer.", False,
        "Het antwoord ligt voor de hand. De vraag benadrukt iets."),
    inv("« Il a rendu l'âme » betekent dat iemand gestorven is. Welke stijlfiguur is dat? Eén woord.",
        ["eufemisme", "euphémisme", "een eufemisme"],
        "Een zachtere manier om over de dood te spreken."),
    mk("Wat doet een enjambement met het lezen van een gedicht?",
       ["je leest door naar het volgende vers", "je stopt na elk vers een hele tijd",
        "je leest het gedicht van onder naar boven", "je slaat de laatste strofe over"], 0,
       "De zin loopt over de grens van het vers en trekt je mee."),
    mk("« Toute la salle applaudit. » Welke stijlfiguur zit hierin?",
       ["een metonymie", "een personificatie", "een paradox", "een anafoor"], 0,
       "De zaal staat voor de mensen die erin zitten."),
    won("Bij een paradox lijken twee ideeën elkaar tegen te spreken.", True,
        "En toch zit er een waarheid in."),
    mk("Wat onderzoek je als je de structuur van een tekst analyseert?",
       ["hoe de inleiding de aandacht trekt", "waarnaar verwijswoorden verwijzen",
        "de dikte van het papier", "het aantal letters in de titel"], [0, 1],
       "Opbouw en structuur bepalen hoe doeltreffend een tekst is."),
    won("Alliteratie is de herhaling van dezelfde beginmedeklinker in woorden dicht bij elkaar.", True,
        "Zoals de s in « ses six sœurs sont sages »."),
    mk("Welk effect heeft een anafoor in een speech?",
       ["het idee blijft beter hangen", "de speech wordt korter",
        "de spreker verbergt zijn mening", "de luisteraar moet antwoorden"], 0,
       "Herhaling aan het begin prent de boodschap in."),
]
