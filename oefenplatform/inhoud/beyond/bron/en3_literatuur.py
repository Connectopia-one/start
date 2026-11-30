# -*- coding: utf-8 -*-
"""Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief (🌍 Beyond doorstroom, Engels).

Uit de vakfiches Engels 1 en 2 van de richtingen moderne talen en
Latijn-moderne talen (3de graad, 2027): literaire genres (ook science
fiction, historische roman, fantasy, utopie en dystopie, slam poetry),
stijlfiguren (ook anafoor, metonymie, paradox, retorische vraag,
woordspeling), protagonist en antagonist, gelaagdheid, ik-verteller en
personele verteller, en literatuurbeleving (relevantie, denkkaders, fictie
en realiteit, recensenten). Die richtingen hebben zwaardere talenfiches; dit
hoofdstuk vult het vak aan. Alle voorbeeldzinnen zijn zelf geschreven, behalve
'The pen is mightier than the sword' (Edward Bulwer-Lytton, 1839, publiek
domein).

Deel 1 zijn de genres, de personages en het vertelperspectief.
Deel 2 zijn de stijlfiguren en de opbouw van een tekst.
"""


def mk(vraag, opties, antwoord, uitleg):
    return dict(type="meerkeuze", vraag=vraag, opties=opties, antwoord=antwoord, uitleg=uitleg)


def won(vraag, antwoord, uitleg):
    return dict(type="waarofniet", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def inv(vraag, antwoord, uitleg):
    return dict(type="invultekst", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


DEEL1 = [
    mk("Een roman speelt in een toekomstige samenleving waar alles gecontroleerd wordt en niemand vrij is. Welk genre is dat?",
       ["a dystopia", "a utopia", "a historical novel", "a fable"], 0,
       "Een dystopie toont een samenleving die helemaal misgelopen is."),
    won("A utopia describes an ideal society.", True,
        "Utopie is het tegenovergestelde van dystopie."),
    mk("Wat is a historical novel?",
       ["een verzonnen verhaal in een echte periode", "een schoolboek over de geschiedenis",
        "een verslag van een echte veldslag", "een biografie van een koning"], 0,
       "De personages kunnen verzonnen zijn, de tijd en de achtergrond zijn echt."),
    mk("Welke van deze zijn fictiegenres?",
       ["fantasy", "science fiction", "an opinion piece", "a historical novel"], [0, 1, 3],
       "Een opiniestuk is non-fictie."),
    inv("Hoe heet in het Engels het personage dat de hoofdpersoon tegenwerkt? Eén woord.",
        ["antagonist", "the antagonist", "an antagonist"],
        "De protagonist is de hoofdpersoon, de antagonist de tegenspeler."),
    mk("Wat is the protagonist?",
       ["het hoofdpersonage", "de tegenspeler", "de verteller", "een nevenpersonage"], 0,
       "Rond de protagonist draait het verhaal."),
    won("The antagonist is always a human being.", False,
        "De tegenkracht kan ook de natuur, de samenleving of iets in de hoofdpersoon zelf zijn."),
    mk("Wat is slam poetry?",
       ["poëzie die je voordraagt voor publiek", "poëzie die altijd veertien regels telt",
        "poëzie zonder klank of ritme", "poëzie die enkel over de natuur gaat"], 0,
       "Bij een slam brengen dichters hun tekst live, vaak in een wedstrijd."),
    mk("Wat doet een personele verteller?",
       ["vertelt in de hij-vorm vanuit één personage", "vertelt in de ik-vorm over zichzelf",
        "spreekt de lezer aan met jij", "vertelt enkel wat de lezer al weet"], 0,
       "Je kijkt mee door de ogen van één personage, maar het verhaal staat in de derde persoon."),
    won("Bij een ik-verteller weet je als lezer enkel wat dat personage weet en voelt.", True,
        "Daarom kan een ik-verteller je ook misleiden."),
    mk("'She wondered if he had read the letter. She hoped not.' Welk vertelperspectief is dat?",
       ["een personele verteller", "een ik-verteller", "een dialoog", "een verteller in de jij-vorm"], 0,
       "Derde persoon, en je kent enkel de gedachten van 'she'."),
    mk("Wat bedoelt men met gelaagdheid in een tekst?",
       ["de tekst heeft meer dan één betekenislaag", "de tekst is in lagen gedrukt",
        "de tekst heeft veel moeilijke woorden", "de tekst bestaat uit korte alinea's"], 0,
       "Een fabel over dieren kan ook iets zeggen over mensen of over politiek."),
    inv("Hoe heet in het Engels het genre van verhalen in een magische wereld met draken en tovenaars? Eén woord.",
        ["fantasy"],
        "Fantasy speelt in een verzonnen wereld waar magie bestaat."),
    won("Science fiction gaat altijd over ruimtereizen.", False,
        "Science fiction gaat over wetenschap en techniek in de toekomst: robots, klonen, nieuwe uitvindingen."),
    mk("Waarom kiest een schrijver voor een ik-verteller?",
       ["je beleeft alles van heel dichtbij", "zo kent de lezer alle gedachten van iedereen",
        "zo moet het verhaal niet in de tijd verlopen", "zo heeft het verhaal geen hoofdpersonage"], 0,
       "Je zit in het hoofd van één personage."),
    mk("Waarover kan je spreken bij literatuurbeleving?",
       ["hoe de fictie verschilt van de realiteit", "of je akkoord gaat met recensenten",
        "hoe de tekst denkkaders in vraag stelt", "de prijs van het boek in de winkel"], [0, 1, 2],
       "Je legt de relevantie van de tekst uit voor jou en voor de samenleving."),
    won("Je mag het oneens zijn met een recensent, als je je mening met de tekst onderbouwt.", True,
        "Een eigen oordeel telt, op voorwaarde dat je het staaft."),
    mk("Waarom schrijft een auteur een dystopie?",
       ["om te waarschuwen voor gevaren in de samenleving", "om de lezer te laten ontspannen met humor",
        "om echte feiten uit het verleden te vertellen", "om uit te leggen hoe je een gedicht schrijft"], 0,
       "Door een donkere toekomst te tonen, kijk je kritischer naar het heden."),
    won("Een haiku rijmt altijd.", False,
        "Een haiku draait om drie korte regels en een beeld, niet om rijm."),
    mk("Een verhaal springt plots naar wat twintig jaar later zal gebeuren. Wat gebruikt de schrijver?",
       ["een flashforward", "een flashback", "een refrein", "een anafoor"], 0,
       "Een sprong vooruit in de tijd."),
]

DEEL2 = [
    mk("'Every day I wait. Every day I hope. Every day I fear.' Welke stijlfiguur is dat?",
       ["een anafoor", "een alliteratie", "een paradox", "een metonymie"], 0,
       "Dezelfde woorden keren terug aan het begin van opeenvolgende zinnen."),
    mk("'The White House announced new rules.' Welke stijlfiguur zit hierin?",
       ["een metonymie", "een personificatie", "een eufemisme", "een anafoor"], 0,
       "Het gebouw staat voor de regering die erin zetelt."),
    mk("'Less is more.' Welke stijlfiguur is dat?",
       ["een paradox", "een vergelijking", "een retorische vraag", "een eufemisme"], 0,
       "Het lijkt tegenstrijdig, maar er zit een waarheid in."),
    mk("'Who wouldn't want to be happy?' Welke stijlfiguur is dat?",
       ["een retorische vraag", "een paradox", "een metonymie", "een anafoor"], 0,
       "Er wordt geen antwoord verwacht; iedereen weet het al."),
    mk("'I used to be a banker, but I lost interest.' Welke stijlfiguur is dat?",
       ["een woordspeling", "een overdrijving", "een metafoor", "een anafoor"], 0,
       "'Interest' betekent zowel interesse als rente."),
    inv("Hoe heet een vraag waarop de schrijver geen antwoord verwacht? Twee woorden.",
        ["retorische vraag", "rhetorical question", "een retorische vraag"],
        "Een retorische vraag zet de lezer aan het denken of benadrukt iets."),
    won("Bij een metonymie noem je iets met een woord dat er nauw mee verbonden is, zoals 'the crown' voor de koning.", True,
        "De kroon hoort bij de koning, dus het ene woord kan het andere vervangen."),
    won("Een paradox is een uitspraak die tegenstrijdig lijkt maar toch iets waars zegt.", True,
        "Zoals 'Less is more'."),
    mk("Wat is een anafoor?",
       ["een herhaling aan het begin van zinnen", "een herhaling aan het einde van zinnen",
        "een zin die doorloopt in de volgende regel", "een woord dat twee betekenissen heeft"], 0,
       "Ana-: het begin. Sprekers gebruiken het om iets in te prenten."),
    mk("'The city never sleeps, and its millions of eyes watch you.' Welke stijlfiguren zitten erin?",
       ["een personificatie", "een overdrijving", "een eufemisme", "een woordspeling"], [0, 1],
       "De stad slaapt en kijkt als een mens, en 'millions of eyes' is overdreven."),
    mk("Welk effect heeft een retorische vraag in een speech?",
       ["de luisteraar denkt mee en stemt in", "de luisteraar moet luidop antwoorden",
        "de spreker geeft toe dat hij twijfelt", "de speech wordt korter en zakelijker"], 0,
       "Het antwoord ligt voor de hand, dus de luisteraar gaat mee."),
    won("Assonance repeats the same consonant sound.", False,
        "Assonance herhaalt een klinkerklank. Herhaalde beginmedeklinkers zijn alliteration."),
    mk("'The cat sat on the mat.' Welk soort rijm hoor je?",
       ["binnenrijm", "gekruist rijm", "omarmend rijm", "gepaard rijm"], 0,
       "Cat, sat en mat rijmen binnen één regel."),
    inv("Hoe heet een woordspeling in het Engels? Eén woord.", ["pun", "a pun", "wordplay"],
        "A pun speelt met woorden die gelijk klinken of twee betekenissen hebben."),
    mk("'The pen is mightier than the sword.' Welke stijlfiguur zit hierin?",
       ["een metonymie", "een alliteratie", "een anafoor", "een retorische vraag"], 0,
       "De pen staat voor het geschreven woord, het zwaard voor geweld. Een zin van Bulwer-Lytton uit 1839."),
    won("Een eufemisme gebruik je om iets harder en directer te zeggen.", False,
        "Een eufemisme verzacht. Het omgekeerde, iets harder zeggen, is geen eufemisme."),
    mk("Een dichter laat een zin doorlopen over twee versregels. Hoe heet dat?",
       ["een enjambement", "een anafoor", "een refrein", "een binnenrijm"], 0,
       "De lezer wordt naar de volgende regel getrokken."),
    mk("Wat onderzoek je als je de opbouw van een tekst analyseert?",
       ["hoe de inleiding de aandacht trekt", "waarnaar verwijswoorden verwijzen",
        "welke tekst het doel het best bereikt", "de kleur van het papier"], [0, 1, 2],
       "Opbouw en structuur bepalen hoe doeltreffend de communicatie is."),
    won("'Time is a thief' is een vergelijking, want de dichter vergelijkt de tijd met een dief.", False,
        "Er staat geen 'like' of 'as'. Het is een metafoor."),
    mk("'Tell me, tell me, tell me why.' Welke stijlfiguur valt het meest op?",
       ["een herhaling", "een paradox", "een metonymie", "een eufemisme"], 0,
       "Het herhalen maakt de vraag dringender."),
]
