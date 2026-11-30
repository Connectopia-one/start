# -*- coding: utf-8 -*-
"""Visies op literatuur, het literaire bedrijf en adaptaties (🌍 Beyond doorstroom, Nederlands).

Uit de vakfiches Nederlands 1 en 2 van de richtingen moderne talen en
Latijn-moderne talen (3de graad, 2027): de visies en functies van literatuur,
de functie en invloed van het literaire bedrijf, de literair-historische
context (modernisme), de receptie van een werk en adaptaties. Die richtingen
hebben zwaardere talenfiches; dit hoofdstuk vult het vak aan met wat daar
extra in staat. Ook voor andere richtingen nuttig.

Deel 1 zijn de visies op literatuur en de context.
Deel 2 is het literaire bedrijf en de adaptaties.
"""


def mk(vraag, opties, antwoord, uitleg):
    return dict(type="meerkeuze", vraag=vraag, opties=opties, antwoord=antwoord, uitleg=uitleg)


def won(vraag, antwoord, uitleg):
    return dict(type="waarofniet", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def inv(vraag, antwoord, uitleg):
    return dict(type="invultekst", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


DEEL1 = [
    mk("Wat bedoelt men met 'l'art pour l'art'?",
       ["kunst die geen ander doel heeft dan zichzelf", "kunst die het volk wil opvoeden",
        "kunst die vooral geld moet opbrengen", "kunst die een politieke partij steunt"], 0,
       "Letterlijk: kunst om de kunst. Het werk staat op zichzelf; dat heet de autonomie van het literaire werk."),
    mk("Een roman klaagt misstanden aan omdat de schrijver de wereld wil verbeteren. Bij welke visie past dat?",
       ["engagement", "l'art pour l'art", "literatuur als ontspanning", "autonomie van het werk"], 0,
       "Geëngageerde literatuur wil iets veranderen in de samenleving."),
    won("Wie literatuur als volksverheffing ziet, wil met boeken gewone mensen ontwikkelen en vormen.", True,
        "Volksverheffing is een vorm van engagement: lezen moest het volk vooruithelpen."),
    won("Een thriller die je vooral leest om je te ontspannen, past bij de visie 'literatuur als entertainment'.", True,
        "Ontspanning is een volwaardige functie van literatuur."),
    mk("Welke functies kan literatuur hebben volgens de verschillende visies?",
       ["ontspannen", "de wereld verbeteren", "je identiteit helpen vormen", "een handleiding vervangen"], [0, 1, 2],
       "Entertainment, engagement en identiteitsontwikkeling zijn drie van de functies."),
    mk("Een dichter wil enkel zijn eigen gevoel zo zuiver mogelijk uitdrukken, zonder boodschap voor de maatschappij. Welke visie is dat?",
       ["de autonomie van het werk", "literatuur als volksverheffing", "geëngageerde literatuur", "literatuur als entertainment"], 0,
       "Het werk hoeft nergens nuttig voor te zijn: l'art pour l'art."),
    won("Volgens de visie van de autonomie moet een literair werk vooral nuttig zijn voor de samenleving.", False,
        "Dat is net de visie van het engagement. Autonome literatuur staat op zichzelf."),
    mk("Hoe kan literatuur bijdragen aan je identiteitsontwikkeling?",
       ["je herkent jezelf in personages", "je leert er de spellingregels uit",
        "je onthoudt er jaartallen mee", "je oefent er je handschrift mee"], 0,
       "Door je in te leven in personages, denk je na over wie je zelf bent en wil zijn."),
    mk("In welke tijd ontstond het modernisme?",
       ["een tijd van onrust, crisis en oorlogsdreiging", "een lange periode van vrede en zekerheid",
        "de bloeitijd van de ridderromans", "de tijd van het vroege nationalisme"], 0,
       "Politieke onrust, economische crises en oorlogsdreiging vormden de achtergrond."),
    won("Het modernisme vormde een breuk met het realisme van de negentiende eeuw.", True,
        "Modernisten vonden dat je de snel veranderende wereld niet meer gewoon kon nabootsen."),
    mk("Welke vraag stellen modernistische auteurs zich?",
       ["of je de wereld nog kan kennen", "hoe je een sonnet correct opbouwt",
        "hoe je zo veel mogelijk boeken verkoopt", "welke taal de oudste van Europa is"], 0,
       "Ze proberen vat te krijgen op snelle ontwikkelingen en twijfelen of dat wel kan."),
    inv("Hoe noem je de heersende manier van denken en voelen in een bepaalde periode? Eén woord.",
        ["tijdsgeest", "de tijdsgeest", "zeitgeist"],
        "De tijdsgeest kleurt hoe schrijvers schrijven en hoe lezers lezen."),
    won("De literair-historische context speelt geen rol als je een literair werk wil begrijpen.", False,
        "Net wel: je legt verbanden tussen een tekst en de tijd waarin hij ontstond."),
    mk("Welke vragen stel je als je de receptie van een werk onderzoekt?",
       ["Hoe werd het onthaald toen het verscheen?", "Stelde het bestaande denkkaders in vraag?",
        "In welk lettertype werd het gedrukt?", "Hoeveel hoofdstukken telt het?"], [0, 1],
       "Receptie is hoe een werk ontvangen wordt, toen en nu."),
    mk("Wat bedoelt men als een tekst 'denkkaders in vraag stelt'?",
       ["je gaat twijfelen aan wat je vanzelfsprekend vond", "de tekst bestaat uit vragen zonder antwoord",
        "de schrijver stelt zijn lezers een quizvraag", "de tekst heeft een kader rond elke alinea"], 0,
       "Een goede tekst kan je doen nadenken over ideeën die iedereen normaal vindt."),
    won("Een werk dat bij verschijnen slecht onthaald werd, kan later als belangrijk gezien worden.", True,
        "De receptie verandert met de tijd en de tijdsgeest."),
    mk("Een schrijver zegt: 'Mijn roman moet niemand iets leren, hij moet alleen mooi zijn.' Welke visie verdedigt hij?",
       ["l'art pour l'art", "volksverheffing", "engagement", "identiteitsontwikkeling"], 0,
       "Schoonheid om zichzelf: de autonomie van het literaire werk."),
    won("Geëngageerde literatuur en literatuur als entertainment sluiten elkaar altijd uit.", False,
        "Een spannend boek kan ook een maatschappelijke boodschap hebben."),
    mk("Een jeugdroman over een meisje dat haar plek zoekt na een verhuis, doet lezers nadenken over wie ze zelf zijn. Welke functie heeft het boek?",
       ["identiteitsontwikkeling", "volksverheffing", "l'art pour l'art", "zuivere informatie"], 0,
       "Literatuur kan een onderdeel zijn van wie je wordt."),
    won("Er bestaat één juiste visie op literatuur waarover iedereen het eens is.", False,
        "Er zijn verschillende visies naast elkaar. Je verbindt ze met een concreet werk."),
]

DEEL2 = [
    mk("Wat hoort bij het literaire bedrijf?",
       ["bibliotheken", "uitgeverijen", "recensenten", "een rijmschema"], [0, 1, 2],
       "Het literaire bedrijf zijn alle mensen en organisaties rond het boek. Een rijmschema hoort bij de tekst zelf."),
    mk("Wat doet een uitgeverij?",
       ["kiest, verzorgt en verspreidt boeken", "schrijft de boeken van auteurs",
        "leent boeken gratis uit aan lezers", "beoordeelt boeken in de krant"], 0,
       "Een uitgeverij kiest manuscripten, laat ze nalezen, drukken en verkopen."),
    inv("Hoe noem je iemand die in een krant of tijdschrift een beoordeling van een boek schrijft? Eén woord.",
        ["recensent", "criticus", "literatuurcriticus"],
        "Een recensent schrijft een recensie."),
    won("Een recensie kan mee bepalen of veel mensen een boek gaan lezen.", True,
        "Recensenten hebben invloed: een lovende recensie zet een boek in de kijker."),
    mk("Welke rol speelt een literaire prijs in het literaire bedrijf?",
       ["hij zet een boek in de kijker", "hij bepaalt de prijs van het boek",
        "hij verbiedt slechte boeken", "hij kiest de kaft van het boek"], 0,
       "Een prijs geeft aandacht en vaak ook meer verkoop."),
    won("Ook literatuurwetenschappers horen bij het literaire bedrijf.", True,
        "Wat zij onderzoeken en onderwijzen, bepaalt mee welke boeken als belangrijk gelden."),
    mk("Hoe veranderen sociale media het literaire bedrijf?",
       ["lezers raden elkaar boeken aan", "uitgeverijen zijn overbodig geworden",
        "recensenten mogen niets meer schrijven", "boeken worden niet meer gedrukt"], 0,
       "Filmpjes en berichten van lezers kunnen een boek tot bestseller maken."),
    won("Bibliotheken spelen geen rol in het literaire bedrijf, want ze verkopen geen boeken.", False,
        "Bibliotheken maken boeken bereikbaar en organiseren leesactiviteiten. Ze horen er zeker bij."),
    mk("Welke van deze ondersteunen de literatuurbeleving?",
       ["een boekenbeurs", "een poëziefestival", "een leesclub in de bib", "een autosalon", "een schrijversbezoek op school"], [0, 1, 2, 4],
       "Literaire evenementen en organisaties brengen lezers en boeken samen."),
    won("Een boek dat een grote prijs wint, wordt daardoor door alle recensenten goed onthaald.", False,
        "Recensenten oordelen zelf. Een prijs maakt nog geen eensgezindheid."),
    mk("Waarom is het literaire bedrijf belangrijk voor hoe we naar literatuur kijken?",
       ["het bepaalt mee welke boeken aandacht krijgen", "het schrijft voor wat je mag lezen",
        "het verandert de inhoud van elk boek", "het kiest welke boeken op school verboden zijn"], 0,
       "Uitgevers, recensenten, prijzen en lezers op sociale media bepalen mee wat zichtbaar is."),
    mk("Wat is een graphic novel als adaptatie van een roman?",
       ["het verhaal verteld in beelden en tekst", "een samenvatting van de roman in punten",
        "een recensie van de roman met foto's", "de roman met een nieuwe kaft"], 0,
       "Een bewerking naar een ander medium, met eigen keuzes in beeld en tekst."),
    won("Bij een adaptatie mag de maker scènes schrappen, personages samenvoegen of het einde veranderen.", True,
        "Een adaptatie is een nieuw werk. Die keuzes kan je vergelijken en bespreken."),
    mk("In de roman vertelt een ik-verteller. Hoe kan een film dat vertelperspectief tonen?",
       ["met een stem die over de beelden vertelt", "door de aftiteling langer te maken",
        "door alle scènes in zwart-wit te filmen", "door de muziek helemaal weg te laten"], 0,
       "Een voice-over, of een camera die door de ogen van het personage kijkt."),
    inv("Hoe noem je de stem die in een film over de beelden heen vertelt?",
        ["voice-over", "voice over", "vertelstem"],
        "Een voice-over laat de gedachten van een verteller horen."),
    won("Een adaptatie is altijd minder waardevol dan het oorspronkelijke boek.", False,
        "Een adaptatie kan het verhaal juist anders belichten of een nieuw publiek bereiken."),
    mk("Waarop let je als je een boek met de verfilming vergelijkt?",
       ["hoe de sfeer gemaakt wordt", "welke personages geschrapt zijn", "het ISBN-nummer van het boek", "de dikte van de kaft"], [0, 1],
       "Je vergelijkt verhaal, personages, perspectief en sfeer, niet de uitvoering van het boek."),
    mk("Waarom kiezen makers van een adaptatie soms een ander einde?",
       ["om aan te sluiten bij een nieuw publiek", "omdat het boek geen einde had",
        "omdat een film nooit mag eindigen zoals een boek", "omdat de schrijver dat altijd eist"], 0,
       "Een ander medium en een ander publiek vragen soms andere keuzes."),
    won("Een theatervoorstelling kan ook een adaptatie van een roman zijn.", True,
        "Film, theater, musical en graphic novel zijn allemaal mogelijke adaptaties."),
    mk("Een uitgeverij brengt een oude roman opnieuw uit met een filmfoto op de kaft, net nu de verfilming in de zalen komt. Wat toont dat?",
       ["dat literair bedrijf en adaptaties elkaar versterken", "dat de roman pas nu geschreven is",
        "dat de film de roman vervangt", "dat de recensenten de film maakten"], 0,
       "Een verfilming doet mensen het boek opnieuw ontdekken, en de uitgeverij speelt daarop in."),
]
