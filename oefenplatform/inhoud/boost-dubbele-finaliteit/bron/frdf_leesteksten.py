# -*- coding: utf-8 -*-
"""Begrijpend lezen: langere Franse teksten.

Toegevoegd op 29 november 2026, na de enquête van een tester die zelf Frans
geeft: er waren te weinig leesopdrachten. De vragen in "Een Franse tekst
begrijpen" staan elk op een tekstje van een paar zinnen. Op het examen lees je
ook langere teksten uit het dagelijkse leven en de werkplek (niveau A2).

Daarom krijgt elk hoofdstuk hier één langere tekst, die bovenaan blijft staan
terwijl je de twintig vragen maakt (de leestekst van het hoofdstuk). Woorden
tussen sterretjes komen in de woordenlijst: daar tik je op voor de vertaling.

Deel 1: een infoblad voor stagiairs in een kinderdagverblijf en een mail van
een stagiaire.
Deel 2: een kort verhaal over een eerste werkdag in een winkel, in de passé
composé en de imparfait.

De teksten zijn zelf geschreven; de personen, de crèche en de winkel zijn
verzonnen.
"""

TEKST1 = """
Texte A — informations pour les stagiaires

Bienvenue à la crèche Les Petits Pas, à Hasselt !

Nous accueillons 36 enfants de 3 mois à 3 ans, dans trois groupes : les
Bébés, les Moyens et les Grands. Chaque groupe a sa salle, sa cuisine et un
petit jardin.

Ton horaire : tu commences à 7 h 30 ou à 9 h 30. Tu travailles sept heures et
demie par jour, avec une pause de 30 minutes à midi. Le mercredi après-midi,
il y a une réunion d'équipe à 14 heures. Tu dois y être.

Quelques règles importantes :

- Lave-toi les mains quand tu arrives, avant chaque repas et après chaque
  *change*.

- Ne donne jamais de nourriture à un enfant sans demander à ta *responsable*.
  Certains enfants ont des *allergies*.

- Ton gsm reste dans ton casier. Tu peux l'utiliser pendant ta pause.

- Les parents posent souvent des questions. Si tu ne connais pas la réponse,
  envoie-les vers la responsable du groupe.

Si tu es malade, téléphone avant 7 heures au 011 23 45 67. N'envoie pas de
message : nous ne lisons pas les messages le matin.

Texte B — un mail

Bonjour Madame Peeters,

Je m'appelle Lotte et je commence mon stage chez vous lundi prochain. J'ai lu
les informations pour les stagiaires et j'ai deux questions.

Je prends le bus et le premier bus arrive à Hasselt à 7 h 40. Est-ce que je
peux toujours commencer à 9 h 30 ? Et pour la réunion du mercredi, est-ce que
je dois apporter quelque chose, par exemple mon *carnet de stage* ?

Dans mon école, j'ai déjà fait un stage chez les enfants de 4 et 5 ans. J'aime
beaucoup chanter et lire des histoires. Je voudrais bien travailler chez les
Grands.

Merci beaucoup et à lundi !

Lotte Janssens
"""

WOORDEN1 = [
    ("change", "het verluieren, een nieuwe pamper aandoen"),
    ("responsable", "de verantwoordelijke, de begeleider"),
    ("allergies", "allergieën"),
    ("carnet de stage", "het stageboekje, de stagemap"),
]

DEEL1 = [
    dict(type="meerkeuze",
         vraag="Voor wie is tekst A geschreven?",
         opties=["voor de ouders van de kinderen", "voor wie stage komt doen in de crèche", "voor de leerkrachten van een school", "voor de kinderen van de grote groep"],
         antwoord=1,
         uitleg="De titel zegt informations pour les stagiaires, en de tekst spreekt de lezer aan met tu: ton horaire, tu commences."),
    dict(type="invultekst",
         vraag="Hoeveel kinderen komen er naar de crèche? Schrijf het getal in cijfers.",
         antwoord=["36"],
         uitleg="Nous accueillons 36 enfants: 36 kinderen, verdeeld over drie groepen."),
    dict(type="meerkeuze",
         vraag="Hoe oud zijn de kinderen in de crèche?",
         opties=["van 3 maanden tot 3 jaar", "van 3 tot 6 jaar", "van 4 tot 5 jaar", "van 1 tot 3 maanden"],
         antwoord=0,
         uitleg="De 3 mois à 3 ans: van drie maanden tot drie jaar. Vier en vijf jaar is de leeftijd uit de vorige stage van Lotte."),
    dict(type="meerkeuze",
         vraag="Wat heeft elke groep?",
         opties=["een eigen zaal", "een eigen keuken", "een eigen bus", "een eigen verantwoordelijke voor de ouders"],
         antwoord=[0, 1],
         uitleg="Chaque groupe a sa salle, sa cuisine et un petit jardin: een zaal, een keuken en een tuintje. Van een bus is geen sprake."),
    dict(type="waarofniet",
         vraag="Een stagiair werkt zeven en een half uur per dag.",
         antwoord=True,
         uitleg="Juist. Tu travailles sept heures et demie par jour, met een pauze van dertig minuten."),
    dict(type="meerkeuze",
         vraag="Wat gebeurt er op woensdagnamiddag?",
         opties=["Er is een teamvergadering.", "De ouders komen op bezoek.", "De crèche is gesloten.", "De kinderen gaan naar het park."],
         antwoord=0,
         uitleg="Le mercredi après-midi, il y a une réunion d'équipe: een vergadering van het team, om 14 uur."),
    dict(type="meerkeuze",
         vraag="Wanneer moet je volgens de regels je handen wassen?",
         opties=["als je aankomt", "voor elke maaltijd", "voor je naar huis gaat", "als je je gsm gebruikt"],
         antwoord=[0, 1],
         uitleg="Quand tu arrives, avant chaque repas et après chaque change: bij aankomst, voor elke maaltijd en na het verluieren."),
    dict(type="waarofniet",
         vraag="Je mag een kind een koekje geven als het honger heeft, zonder iets te vragen.",
         antwoord=False,
         uitleg="Niet juist. Ne donne jamais de nourriture sans demander à ta responsable: eerst vragen, want sommige kinderen hebben allergieën."),
    dict(type="meerkeuze",
         vraag="Waar blijft je gsm tijdens het werk?",
         opties=["in je jaszak", "in je kastje", "in de keuken van de groep", "bij de verantwoordelijke"],
         antwoord=1,
         uitleg="Ton gsm reste dans ton casier: in je kastje. Je mag hem gebruiken tijdens je pauze."),
    dict(type="meerkeuze",
         vraag="Een ouder stelt je een vraag en je weet het antwoord niet. Wat doe je?",
         opties=["Je zegt dat je het niet weet en gaat gewoon verder.", "Je stuurt de ouder door naar de verantwoordelijke.", "Je belt zelf naar het nummer van de crèche.", "Je zoekt het antwoord snel op je gsm op."],
         antwoord=1,
         uitleg="Si tu ne connais pas la réponse, envoie-les vers la responsable du groupe: stuur ze door naar de verantwoordelijke."),
    dict(type="waarofniet",
         vraag="Als je ziek bent, mag je voor 7 uur een berichtje sturen.",
         antwoord=False,
         uitleg="Niet juist. Téléphone avant 7 heures en N'envoie pas de message: je moet bellen, want 's morgens leest niemand berichten."),
    dict(type="invultekst",
         vraag="Voor welk uur moet je bellen als je ziek bent? Schrijf het uur in cijfers.",
         antwoord=["7"],
         uitleg="Téléphone avant 7 heures: voor zeven uur 's morgens."),
    dict(type="meerkeuze",
         vraag="Waarom schrijft Lotte de mail?",
         opties=["om haar stage van maandag af te zeggen", "om twee vragen te stellen voor haar stage", "om te klagen over de bus naar Hasselt", "om een stage in een andere crèche te vragen"],
         antwoord=1,
         uitleg="J'ai lu les informations et j'ai deux questions: ze stelt twee vragen voor ze begint."),
    dict(type="meerkeuze",
         vraag="Waarom wil Lotte om 9.30 uur beginnen?",
         opties=["Haar eerste bus komt pas om 7.40 uur aan.", "Ze heeft 's morgens nog les op school.", "Ze moet eerst haar broer naar school brengen.", "De crèche gaat pas om 9 uur open."],
         antwoord=0,
         uitleg="Le premier bus arrive à Hasselt à 7 h 40: dan is ze te laat voor 7.30 uur, dus vraagt ze of het altijd om 9.30 uur kan."),
    dict(type="waarofniet",
         vraag="Lotte vraagt of ze iets moet meebrengen naar de vergadering.",
         antwoord=True,
         uitleg="Juist. Est-ce que je dois apporter quelque chose, par exemple mon carnet de stage ?"),
    dict(type="meerkeuze",
         vraag="Wat weet je over de vorige stage van Lotte?",
         opties=["Ze werkte met kinderen van 4 en 5 jaar.", "Ze deed die stage al in deze crèche.", "Ze werkte toen vooral met baby's.", "Ze deed die stage in een schoenwinkel."],
         antwoord=0,
         uitleg="J'ai déjà fait un stage chez les enfants de 4 et 5 ans: met kinderen van vier en vijf jaar."),
    dict(type="meerkeuze",
         vraag="Wat doet Lotte graag?",
         opties=["zingen", "verhalen voorlezen", "koken voor de groep", "met de bus rijden"],
         antwoord=[0, 1],
         uitleg="J'aime beaucoup chanter et lire des histoires: zingen en verhalen lezen."),
    dict(type="invultekst",
         vraag="In welke groep wil Lotte werken? Vul de naam van de groep in, zoals in de tekst.",
         antwoord=["les Grands", "Grands", "les grands", "grands"],
         uitleg="Je voudrais bien travailler chez les Grands: de groep van de oudste kinderen."),
    dict(type="meerkeuze",
         vraag="Hoe begint en eindigt Lotte haar mail?",
         opties=[
             "Bonjour Madame Peeters … Merci beaucoup et à lundi !",
             "Salut Madame Peeters … Bisous et à plus tard !",
             "Cher ami … À bientôt et bonne journée à vous !",
             "Madame, Monsieur … Je vous prie d'agréer mes salutations.",
         ],
         antwoord=0,
         uitleg="Ze schrijft aan een volwassene die ze kent van naam: Bonjour Madame Peeters. Ze sluit vriendelijk af met merci en à lundi. Salut en bisous zijn voor vrienden."),
    dict(type="waarofniet",
         vraag="De crèche werkt met drie groepen kinderen.",
         antwoord=True,
         uitleg="Juist. Dans trois groupes : les Bébés, les Moyens et les Grands."),
]

TEKST2 = """
Mon premier jour au magasin

Samedi dernier, j'ai commencé mon job d'étudiant dans un magasin de
chaussures, à Genk. J'étais un peu nerveux, parce que c'était la première fois
que je travaillais dans un magasin.

Je suis arrivé à 8 h 45. La *gérante*, Madame Claes, m'a donné un t-shirt
bleu avec le nom du magasin. Elle m'a montré la *caisse*, le stock et les
étagères. « Aujourd'hui, tu ranges les boîtes et tu aides les clients »,
a-t-elle dit.

Le matin, il n'y avait pas beaucoup de clients. J'ai rangé des boîtes dans le
stock et j'ai mis des prix sur les nouvelles baskets. Vers onze heures, une
dame est entrée avec deux enfants. Elle cherchait des bottes pour sa fille, en
pointure 32. J'ai cherché pendant dix minutes, mais je n'ai pas trouvé la bonne
boîte. Madame Claes est venue m'aider. Les bottes étaient sur la mauvaise
étagère ! La dame a souri et elle a acheté deux paires.

L'après-midi, il y avait beaucoup de monde. Un monsieur voulait *rendre* des
chaussures, mais il n'avait pas son *ticket de caisse*. Je ne savais pas quoi
faire. J'ai demandé à Madame Claes. Elle a expliqué au monsieur qu'il pouvait
avoir un bon d'achat, mais pas son argent.

À 18 heures, j'étais très fatigué, mais content. Madame Claes m'a dit : « Tu as
bien travaillé. Tu reviens samedi prochain ? » J'ai dit oui tout de suite.

Simon
"""

WOORDEN2 = [
    ("gérante", "de zaakvoerster, de bazin van de winkel"),
    ("caisse", "de kassa"),
    ("rendre", "hier: terugbrengen naar de winkel"),
    ("ticket de caisse", "het kasticket"),
]

DEEL2 = [
    dict(type="meerkeuze",
         vraag="Waarover gaat de tekst?",
         opties=["over de eerste werkdag van Simon in een schoenwinkel", "over een dame die in Genk laarzen koopt voor haar zoon", "over een winkel die zaterdag nieuwe schoenen verkoopt", "over de school van Simon en zijn eerste schooldag"],
         antwoord=0,
         uitleg="Mon premier jour au magasin: Simon vertelt over zijn eerste dag als jobstudent in een schoenwinkel."),
    dict(type="waarofniet",
         vraag="Simon had al eerder in een winkel gewerkt.",
         antwoord=False,
         uitleg="Niet juist. C'était la première fois que je travaillais dans un magasin: het was de eerste keer."),
    dict(type="meerkeuze",
         vraag="Hoe voelde Simon zich in het begin?",
         opties=["boos", "een beetje zenuwachtig", "erg moe", "heel blij en rustig"],
         antwoord=1,
         uitleg="J'étais un peu nerveux: ik was een beetje zenuwachtig."),
    dict(type="meerkeuze",
         vraag="Wat kreeg Simon van Madame Claes?",
         opties=["een blauw T-shirt", "een paar nieuwe schoenen", "een sleutel van de winkel", "een kasticket"],
         antwoord=0,
         uitleg="Elle m'a donné un t-shirt bleu avec le nom du magasin: een blauw T-shirt met de naam van de winkel."),
    dict(type="meerkeuze",
         vraag="Wat liet Madame Claes hem zien?",
         opties=["de kassa", "het stock", "haar kantoor", "de parking"],
         antwoord=[0, 1],
         uitleg="Elle m'a montré la caisse, le stock et les étagères: de kassa, het stock en de rekken."),
    dict(type="invultekst",
         vraag="Hoe laat kwam Simon aan? Schrijf het uur zoals in de tekst, bijvoorbeeld 9 h 15.",
         antwoord=["8 h 45", "8h45", "8.45"],
         uitleg="Je suis arrivé à 8 h 45: om kwart voor negen."),
    dict(type="waarofniet",
         vraag="In de voormiddag was het heel druk in de winkel.",
         antwoord=False,
         uitleg="Niet juist. Le matin, il n'y avait pas beaucoup de clients. Het was pas druk in de namiddag."),
    dict(type="meerkeuze",
         vraag="Wat deed Simon in de voormiddag?",
         opties=["dozen opruimen in het stock", "prijzen op de nieuwe sportschoenen zetten", "aan de kassa staan", "de vitrine schoonmaken"],
         antwoord=[0, 1],
         uitleg="J'ai rangé des boîtes dans le stock et j'ai mis des prix sur les nouvelles baskets."),
    dict(type="meerkeuze",
         vraag="Wat zocht de dame?",
         opties=["sportschoenen voor haarzelf", "laarzen voor haar dochter", "sandalen voor haar twee kinderen", "laarzen voor haar zoon"],
         antwoord=1,
         uitleg="Elle cherchait des bottes pour sa fille: laarzen voor haar dochter, in maat 32."),
    dict(type="invultekst",
         vraag="Welke schoenmaat zocht de dame? Schrijf het getal in cijfers.",
         antwoord=["32"],
         uitleg="En pointure 32: in maat 32. La pointure is de schoenmaat."),
    dict(type="meerkeuze",
         vraag="Waarom vond Simon de laarzen niet?",
         opties=["Ze waren uitverkocht.", "Ze stonden op het verkeerde rek.", "Hij zocht in de verkeerde maat.", "Madame Claes had ze verkocht."],
         antwoord=1,
         uitleg="Les bottes étaient sur la mauvaise étagère: ze stonden op het verkeerde rek."),
    dict(type="waarofniet",
         vraag="De dame kocht uiteindelijk twee paar schoenen.",
         antwoord=True,
         uitleg="Juist. La dame a souri et elle a acheté deux paires."),
    dict(type="meerkeuze",
         vraag="Wat wilde de meneer in de namiddag?",
         opties=["schoenen terugbrengen", "een bon kopen voor zijn vrouw", "met de zaakvoerster spreken over een job", "nieuwe laarzen passen"],
         antwoord=0,
         uitleg="Un monsieur voulait rendre des chaussures: hij wilde schoenen terugbrengen."),
    dict(type="meerkeuze",
         vraag="Wat was het probleem van de meneer?",
         opties=["Hij had zijn kasticket niet bij.", "De schoenen waren al kapot.", "Hij sprak geen woord Frans.", "De winkel ging net dicht om 18 uur."],
         antwoord=0,
         uitleg="Il n'avait pas son ticket de caisse: hij had zijn kasticket niet."),
    dict(type="meerkeuze",
         vraag="Wat kreeg de meneer uiteindelijk?",
         opties=["zijn geld terug", "een aankoopbon", "nieuwe schoenen", "niets"],
         antwoord=1,
         uitleg="Il pouvait avoir un bon d'achat, mais pas son argent: een aankoopbon, geen geld."),
    dict(type="waarofniet",
         vraag="Simon wist zelf wat hij moest doen met de meneer.",
         antwoord=False,
         uitleg="Niet juist. Je ne savais pas quoi faire. J'ai demandé à Madame Claes: hij wist het niet en vroeg het aan de zaakvoerster."),
    dict(type="waarofniet",
         vraag="Om 18 uur was Simon moe maar tevreden.",
         antwoord=True,
         uitleg="Juist. J'étais très fatigué, mais content."),
    dict(type="meerkeuze",
         vraag="Wat vraagt Madame Claes aan het einde?",
         opties=["of Simon volgende zaterdag terugkomt", "of Simon morgen vroeger kan komen", "of Simon het T-shirt wil houden", "of Simon de dozen nog wil opruimen"],
         antwoord=0,
         uitleg="Tu reviens samedi prochain ? Kom je volgende zaterdag terug? Simon zegt meteen ja."),
    dict(type="meerkeuze",
         vraag="In welke zinnen staat een werkwoord in de imparfait?",
         opties=["J'étais un peu nerveux.", "Elle cherchait des bottes.", "Je suis arrivé à 8 h 45.", "La dame a souri."],
         antwoord=[0, 1],
         uitleg="Étais en cherchait eindigen op -ais en -ait: imparfait, voor een toestand of iets wat bezig was. Suis arrivé en a souri zijn passé composé."),
    dict(type="invultekst",
         vraag="Welk Frans woord in de tekst betekent 'rekken'?",
         antwoord=["étagères", "les étagères", "etagères", "etageres"],
         uitleg="Les étagères zijn de rekken in de winkel. De bottes étaient sur la mauvaise étagère: op het verkeerde rek."),
]
