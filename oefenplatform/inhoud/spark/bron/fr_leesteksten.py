# -*- coding: utf-8 -*-
"""Begrijpend lezen: langere Franse teksten.

Toegevoegd op 29 november 2026, na de enquête van een tester die zelf Frans
geeft: er waren te weinig leesopdrachten. De vragen in "Een Franse tekst
lezen" staan elk op een tekstje van een paar zinnen. Hier lees je één langere
tekst uit het dagelijkse leven, die bovenaan blijft staan terwijl je de
twintig vragen maakt (de leestekst van het hoofdstuk). Woorden tussen
sterretjes komen in de woordenlijst: daar tik je op voor de vertaling.

Deel 1: een affiche van een sportkamp en een bericht van een vriendin.
Deel 2: een kort verhaal over een kat die weg is.

De teksten zijn zelf geschreven; de personen en het kamp zijn verzonnen.
"""

TEKST1 = """
Texte A — une affiche

Stage multisport à Namur, pendant les vacances de Pâques !

Pour qui ? Pour les jeunes de 11 à 14 ans.
Quand ? Du lundi 6 au vendredi 10 avril, de 9 heures à 16 heures.
Où ? Au centre sportif Les Peupliers, rue du Parc 12, à Namur.

Au programme : le matin, du football, du basket et du tennis. L'après-midi,
de l'escalade, de la natation à la piscine du centre et des jeux en équipe.
Le vendredi, il y a un grand tournoi et une fête avec les parents.

Prix : 120 euros pour la semaine. Le deuxième enfant de la famille paie 100
euros. Le repas de midi est compris. Apporte ta *gourde*, ton maillot de bain
et des *baskets* propres pour la salle.

Inscriptions : sur notre site, avant le 20 mars.

Texte B — un message

Salut Lucas !

Tu as vu l'affiche du stage à Namur ? Moi, je vais m'inscrire avec mon petit
frère Hugo. J'adore l'escalade, mais je n'aime pas beaucoup nager. Hugo, lui,
veut surtout jouer au foot.

Tu viens avec nous ? Ma mère peut nous *conduire* le matin, parce qu'elle
travaille à Namur. Le soir, c'est ton père qui vient nous *chercher* ?

Réponds-moi vite, il faut s'inscrire avant le 20 mars !

Bisous,
Inès
"""

WOORDEN1 = [
    ("gourde", "een drinkbus"),
    ("baskets", "sportschoenen"),
    ("conduire", "met de auto brengen, voeren"),
    ("chercher", "hier: ophalen"),
]

DEEL1 = [
    dict(type="meerkeuze",
         vraag="Wat voor tekst is tekst A?",
         opties=["een affiche voor een sportkamp", "een brief van een school", "een menu van een restaurant", "een verhaal over een tornooi"],
         antwoord=0,
         uitleg="Tekst A geeft wat, voor wie, wanneer, waar en hoeveel. Dat is een affiche die reclame maakt voor een stage, een kamp."),
    dict(type="meerkeuze",
         vraag="Voor wie is het kamp?",
         opties=["voor kinderen van 6 tot 10 jaar", "voor jongeren van 11 tot 14 jaar", "voor ouders en hun kinderen", "voor jongeren vanaf 16 jaar"],
         antwoord=1,
         uitleg="Pour les jeunes de 11 à 14 ans: voor jongeren van 11 tot 14 jaar. Zes en tien zijn de datums, geen leeftijden."),
    dict(type="invultekst",
         vraag="Hoeveel dagen duurt het kamp? Schrijf het getal in cijfers.",
         antwoord="5",
         uitleg="Du lundi au vendredi: van maandag tot vrijdag, dat zijn vijf dagen."),
    dict(type="meerkeuze",
         vraag="Welke sporten doe je in de VOORMIDDAG?",
         opties=["voetbal", "basket", "klimmen", "zwemmen"],
         antwoord=[0, 1],
         uitleg="Le matin: du football, du basket et du tennis. Klimmen (l'escalade) en zwemmen (la natation) zijn in de namiddag."),
    dict(type="waarofniet",
         vraag="Op vrijdag mogen de ouders naar het kamp komen.",
         antwoord=True,
         uitleg="Juist. Le vendredi, il y a une fête avec les parents: een feest met de ouders."),
    dict(type="invultekst",
         vraag="Hoeveel betaalt het tweede kind van een gezin? Schrijf het getal in cijfers, zonder 'euro'.",
         antwoord="100",
         uitleg="Le deuxième enfant de la famille paie 100 euros. Het eerste kind betaalt 120 euro."),
    dict(type="waarofniet",
         vraag="Je moet zelf een lunchpakket meebrengen.",
         antwoord=False,
         uitleg="Niet juist. Le repas de midi est compris: het middageten is inbegrepen."),
    dict(type="meerkeuze",
         vraag="Wat moet je meebrengen naar het kamp?",
         opties=["een drinkbus", "een zwempak", "een tennisracket", "een fiets"],
         antwoord=[0, 1],
         uitleg="Apporte ta gourde, ton maillot de bain et des baskets: een drinkbus, een zwempak en propere sportschoenen. Een racket of fiets staat er niet."),
    dict(type="meerkeuze",
         vraag="Tot wanneer kan je je inschrijven?",
         opties=["tot 6 april", "tot 10 april", "tot 20 maart", "tot de eerste kampdag"],
         antwoord=2,
         uitleg="Inscriptions avant le 20 mars: inschrijven voor 20 maart. Dat staat ook in het bericht van Inès."),
    dict(type="meerkeuze",
         vraag="Waar vind je het kamp?",
         opties=["in een school in Namen", "in het sportcentrum Les Peupliers", "in een park naast de piscine", "bij Inès thuis in Namen"],
         antwoord=1,
         uitleg="Où ? Au centre sportif Les Peupliers: in het sportcentrum. Rue du Parc is de straat, geen park."),
    dict(type="meerkeuze",
         vraag="Wat voor tekst is tekst B?",
         opties=["een bericht van Inès aan Lucas", "een antwoord van Lucas aan Inès", "een mail van het kamp aan de ouders", "een brief van Hugo aan zijn moeder"],
         antwoord=0,
         uitleg="Salut Lucas ! … Bisous, Inès: Inès schrijft aan Lucas."),
    dict(type="meerkeuze",
         vraag="Met wie gaat Inès naar het kamp?",
         opties=["met haar moeder", "met haar kleine broer", "met haar oudere zus", "met haar vader"],
         antwoord=1,
         uitleg="Je vais m'inscrire avec mon petit frère Hugo: met haar kleine broer Hugo."),
    dict(type="waarofniet",
         vraag="Inès zwemt heel graag.",
         antwoord=False,
         uitleg="Niet juist. Je n'aime pas beaucoup nager: ze zwemt niet zo graag. Ze houdt wel van klimmen."),
    dict(type="meerkeuze",
         vraag="Wat wil Hugo vooral doen?",
         opties=["klimmen", "zwemmen", "voetballen", "tennissen"],
         antwoord=2,
         uitleg="Hugo, lui, veut surtout jouer au foot: hij wil vooral voetballen."),
    dict(type="waarofniet",
         vraag="De moeder van Inès kan 's morgens rijden omdat ze in Namen werkt.",
         antwoord=True,
         uitleg="Juist. Ma mère peut nous conduire le matin, parce qu'elle travaille à Namur."),
    dict(type="meerkeuze",
         vraag="Wat vraagt Inès aan Lucas?",
         opties=["of hij meegaat naar het kamp", "of zijn vader hen 's avonds ophaalt", "of hij haar zwempak heeft", "of hij al ingeschreven is voor de school"],
         antwoord=[0, 1],
         uitleg="Tu viens avec nous ? en Le soir, c'est ton père qui vient nous chercher ? Twee vragen: ga je mee, en haalt je vader ons op?"),
    dict(type="invultekst",
         vraag="Om hoe laat begint een kampdag? Schrijf het uur in cijfers.",
         antwoord="9",
         uitleg="De 9 heures à 16 heures: van 9 uur tot 16 uur."),
    dict(type="meerkeuze",
         vraag="Wat betekent 'Réponds-moi vite' aan het einde?",
         opties=["Antwoord me snel.", "Bel me morgen.", "Kom me snel halen.", "Schrijf je snel in."],
         antwoord=0,
         uitleg="Répondre is antwoorden, vite is snel. Het is een gebiedende wijs: antwoord me snel."),
    dict(type="invultekst",
         vraag="Inès zegt waarom Lucas snel moet antwoorden. Vul het Franse woord aan: 'il faut s'… avant le 20 mars'.",
         antwoord="inscrire",
         uitleg="S'inscrire betekent zich inschrijven. Het staat ook op de affiche: Inscriptions."),
    dict(type="meerkeuze",
         vraag="Welke zin vat het bericht van Inès het best samen?",
         opties=[
             "Inès gaat naar het kamp en vraagt of Lucas meegaat.",
             "Inès wil niet naar het kamp omdat ze niet zwemt.",
             "Inès vraagt Lucas om haar broer naar het voetbal te brengen.",
             "Inès vertelt over het tornooi van vorig jaar.",
         ],
         antwoord=0,
         uitleg="Inès schrijft zich in met Hugo, vraagt of Lucas mee wil en regelt het vervoer. Dat ze niet graag zwemt, houdt haar niet tegen."),
]

TEKST2 = """
Où est Minou ?

Ce matin, Chloé se lève à sept heures. Elle va dans la cuisine pour donner à
manger à Minou, son chat gris. Mais Minou n'est pas là. Il n'est pas dans le
jardin, il n'est pas sous le lit et il n'est pas sur le *canapé*.

Chloé est triste. Elle téléphone à sa copine Yasmine. « Minou a *disparu* !
Tu peux m'aider ? » Yasmine arrive dix minutes plus tard avec son vélo. Les
deux filles cherchent dans la rue. Elles demandent aux *voisins* : « Vous avez
vu un chat gris avec une tache blanche sur le nez ? » Personne n'a vu Minou.

Alors, Chloé fait une petite affiche avec une photo de Minou et son numéro de
téléphone. Yasmine met les affiches dans les magasins de la rue.

À midi, le téléphone sonne. C'est Monsieur Martin, le vieux voisin d'en face.
« Bonjour Chloé ! Ton chat est dans mon garage. Il dort sur une vieille
*couverture*. Hier soir, j'ai laissé la porte ouverte. »

Chloé et Yasmine courent chez Monsieur Martin. Minou est là, il se réveille
et il dit « miaou ». Chloé est très contente. Elle donne un gros *bisou* à
son chat et elle dit merci à Monsieur Martin. Le soir, elle mange une glace
avec Yasmine pour fêter le retour de Minou.
"""

WOORDEN2 = [
    ("canapé", "de zetel, de sofa"),
    ("disparu", "verdwenen"),
    ("voisins", "de buren"),
    ("couverture", "een deken"),
    ("bisou", "een kusje"),
]

DEEL2 = [
    dict(type="meerkeuze",
         vraag="Waarover gaat het verhaal?",
         opties=["over een kat die weg is en terugkomt", "over twee vriendinnen die een kat kopen", "over een buurman die een nieuwe garage bouwt", "over een fietstocht door de straat"],
         antwoord=0,
         uitleg="Minou is 's morgens weg, Chloé en Yasmine zoeken hem, en 's middags vindt de buurman hem in zijn garage."),
    dict(type="invultekst",
         vraag="Om hoe laat staat Chloé op? Schrijf het uur in cijfers.",
         antwoord="7",
         uitleg="Chloé se lève à sept heures: om zeven uur."),
    dict(type="meerkeuze",
         vraag="Waarom gaat Chloé eerst naar de keuken?",
         opties=["om te ontbijten", "om haar kat eten te geven", "om Yasmine te bellen", "om een affiche te maken"],
         antwoord=1,
         uitleg="Elle va dans la cuisine pour donner à manger à Minou: om Minou eten te geven."),
    dict(type="meerkeuze",
         vraag="Waar zoekt Chloé eerst, nog in huis en in de tuin?",
         opties=["in de tuin", "onder het bed", "in de garage", "in de winkels"],
         antwoord=[0, 1],
         uitleg="Il n'est pas dans le jardin, il n'est pas sous le lit, il n'est pas sur le canapé. In de garage en de winkels zoekt ze niet zelf."),
    dict(type="waarofniet",
         vraag="Yasmine komt te voet naar Chloé.",
         antwoord=False,
         uitleg="Niet juist. Yasmine arrive avec son vélo: ze komt met de fiets."),
    dict(type="meerkeuze",
         vraag="Hoe ziet Minou eruit?",
         opties=["zwart met een witte vlek op de staart", "grijs met een witte vlek op de neus", "wit met een grijze vlek op de neus", "grijs met witte poten en oren"],
         antwoord=1,
         uitleg="Un chat gris avec une tache blanche sur le nez: een grijze kat met een witte vlek op de neus."),
    dict(type="waarofniet",
         vraag="De buren hebben Minou gezien in de straat.",
         antwoord=False,
         uitleg="Niet juist. Personne n'a vu Minou: niemand heeft Minou gezien."),
    dict(type="meerkeuze",
         vraag="Wat staat er op de affiche van Chloé?",
         opties=["een foto van Minou", "haar telefoonnummer", "het adres van de buurman", "een beloning in euro"],
         antwoord=[0, 1],
         uitleg="Une affiche avec une photo de Minou et son numéro de téléphone. Een adres of een beloning staat er niet op."),
    dict(type="meerkeuze",
         vraag="Wie hangt de affiches op in de winkels?",
         opties=["Chloé", "Yasmine", "Monsieur Martin", "de moeder van Chloé"],
         antwoord=1,
         uitleg="Yasmine met les affiches dans les magasins: Yasmine hangt ze op."),
    dict(type="invultekst",
         vraag="Wanneer belt Monsieur Martin? Vul het Franse woord uit de tekst in: 'À …, le téléphone sonne.'",
         antwoord="midi",
         uitleg="À midi betekent om twaalf uur 's middags."),
    dict(type="meerkeuze",
         vraag="Wie is Monsieur Martin?",
         opties=["de vader van Yasmine, die fietst", "de oude buurman van de overkant", "de dierenarts van de kat Minou", "de leerkracht Frans van Chloé"],
         antwoord=1,
         uitleg="Le vieux voisin d'en face: de oude buurman van de overkant."),
    dict(type="waarofniet",
         vraag="Minou slaapt in de garage op een oude deken.",
         antwoord=True,
         uitleg="Juist. Il dort sur une vieille couverture: hij slaapt op een oude deken."),
    dict(type="meerkeuze",
         vraag="Hoe kon Minou in de garage komen?",
         opties=["De buurman heeft hem binnengedragen.", "De deur stond gisteravond open.", "Yasmine heeft hem daar gezet.", "Het raam van de garage was kapot."],
         antwoord=1,
         uitleg="Hier soir, j'ai laissé la porte ouverte: gisteravond liet de buurman de deur open."),
    dict(type="waarofniet",
         vraag="Monsieur Martin is boos op Chloé omdat haar kat in zijn garage zit.",
         antwoord=False,
         uitleg="Niet juist. Hij begint met Bonjour Chloé en belt om te helpen. Nergens staat dat hij boos is."),
    dict(type="meerkeuze",
         vraag="Wat doet Chloé als ze Minou terugziet?",
         opties=["Ze geeft hem een dikke kus.", "Ze bedankt de buurman.", "Ze geeft Minou meteen eten.", "Ze belt haar mama op het werk."],
         antwoord=[0, 1],
         uitleg="Elle donne un gros bisou à son chat et elle dit merci à Monsieur Martin. Eten geven en bellen staat er niet."),
    dict(type="waarofniet",
         vraag="'s Avonds eten Chloé en Yasmine samen een ijsje.",
         antwoord=True,
         uitleg="Juist. Le soir, elle mange une glace avec Yasmine pour fêter le retour de Minou."),
    dict(type="meerkeuze",
         vraag="Wat betekent 'pour fêter le retour de Minou'?",
         opties=["om te vieren dat Minou terug is", "om Minou te laten slapen", "om Minou een nieuwe naam te geven", "om de buurman te verrassen"],
         antwoord=0,
         uitleg="Fêter is vieren, le retour is de terugkeer: ze vieren dat Minou terug is."),
    dict(type="meerkeuze",
         vraag="Hoe voelt Chloé zich in het begin en op het einde van het verhaal?",
         opties=["eerst blij, dan boos", "eerst verdrietig, dan heel blij", "eerst bang, dan moe", "de hele tijd een beetje boos"],
         antwoord=1,
         uitleg="Chloé est triste in het begin, en Chloé est très contente als Minou terug is."),
    dict(type="invultekst",
         vraag="Vul het woord uit de tekst in dat 'buren' betekent: 'Elles demandent aux … '.",
         antwoord="voisins",
         uitleg="Les voisins zijn de buren. Monsieur Martin is le voisin, één buurman."),
    dict(type="meerkeuze",
         vraag="In welke tijd staat het grootste deel van het verhaal?",
         opties=["in de présent", "in de futur proche", "in de passé récent", "in de impératif"],
         antwoord=0,
         uitleg="Se lève, va, téléphone, arrive, cherchent: het verhaal staat in de présent. Alleen de buurman vertelt iets van gisteren in de passé composé: j'ai laissé."),
]
