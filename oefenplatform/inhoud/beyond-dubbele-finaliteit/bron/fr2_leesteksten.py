# -*- coding: utf-8 -*-
"""Begrijpend lezen: langere Franse teksten.

Toegevoegd op 28 november 2026, na de enquête van een tester die zelf Frans
geeft: er waren te weinig leesopdrachten. De vragen in "Een Franse tekst
lezen" staan elk op een tekstje van een paar zinnen. Op het examen lees je ook
langere teksten uit het dagelijkse leven, zoals een advertentie, een mail of
een kort verhaal (niveau A2+).

Daarom krijgt elk hoofdstuk hier één langere tekst, die bovenaan blijft staan
terwijl je de twintig vragen maakt (de leestekst van het hoofdstuk). Woorden
tussen sterretjes komen in de woordenlijst: daar tik je op voor de vertaling.

Deel 1: een jobadvertentie en een mail die erop antwoordt.
Deel 2: een kort verhaal in de passé composé en de imparfait.

De teksten zijn zelf geschreven; de personen en de camping zijn verzonnen.
"""

TEKST1 = """
Texte A — une annonce

Le camping Les Trois Rivières, à Durbuy, cherche des jeunes pour l'été !

Tu as plus de 17 ans ? Tu aimes travailler avec les gens ? Nous cherchons deux
animateurs pour le club des enfants (de 4 à 10 ans), une personne pour
l'accueil et la réception, et trois aides en cuisine pour le restaurant du
camping.

Période : du 1er juillet au 31 août. Tu peux aussi travailler un seul mois.
Horaire : 6 heures par jour, 5 jours par semaine. Le *logement* est gratuit,
dans une tente pour le personnel.

Pour l'accueil, tu dois parler français et néerlandais. L'anglais est un
*atout*.

Envoie ton CV et une courte lettre de motivation avant le 15 avril à Madame
Claire Henrard, par mail ou par la poste.

Texte B — un mail

Madame Henrard,

J'ai lu votre annonce sur le site de l'école et je voudrais travailler au club
des enfants en juillet. J'ai 18 ans et je suis en sixième année. Depuis deux
ans, je suis moniteur dans un *mouvement de jeunesse*, le samedi après-midi. Je
joue aussi de la guitare et je connais beaucoup de jeux.

Je ne pourrai pas travailler en août, parce que je pars en vacances avec ma
famille. Est-ce que c'est un problème ?

Vous trouverez mon CV en *pièce jointe*. Je suis libre pour un *entretien* le
mercredi.

Je vous remercie d'avance.

Thomas Wouters
"""

WOORDEN1 = [
    ("logement", "de plek waar je verblijft en slaapt"),
    ("atout", "een troef, een pluspunt"),
    ("mouvement de jeunesse", "een jeugdbeweging"),
    ("pièce jointe", "een bijlage bij een mail"),
    ("entretien", "hier: een sollicitatiegesprek"),
]

DEEL1 = [
    dict(type="meerkeuze",
         vraag="Wat voor tekst is tekst A?",
         opties=["een vacature, een jobaanbieding", "een reclame voor een vakantie", "een krantenartikel", "een gebruiksaanwijzing"],
         antwoord=0,
         uitleg="De camping cherche des jeunes pour l'été: hij zoekt jongeren om te werken, met de uren, de periode en hoe je kan solliciteren."),
    dict(type="meerkeuze",
         vraag="Wie zoekt de camping?",
         opties=["jongeren die in de zomer willen werken", "kinderen voor de kinderclub", "gezinnen die op vakantie willen", "leerkrachten voor een zomerschool"],
         antwoord=0,
         uitleg="Cherche des jeunes pour l'été: jongeren voor de zomer. De kinderen komen naar de club, maar die zoekt de camping niet."),
    dict(type="invultekst",
         vraag="Je moet ouder zijn dan … jaar. Vul het getal uit de advertentie in cijfers in.",
         antwoord=["17"],
         uitleg="Tu as plus de 17 ans ? Plus de betekent meer dan."),
    dict(type="invultekst",
         vraag="Hoeveel mensen zoekt de camping in totaal? Schrijf het getal in cijfers.",
         antwoord=["6"],
         uitleg="Deux animateurs, une personne pour l'accueil et trois aides en cuisine: twee plus één plus drie is zes."),
    dict(type="waarofniet",
         vraag="Je moet de hele zomer werken, twee maanden lang.",
         antwoord=False,
         uitleg="Niet waar. Tu peux aussi travailler un seul mois: je mag ook maar één maand werken."),
    dict(type="meerkeuze",
         vraag="Hoeveel uur werk je per week?",
         opties=["30 uur", "6 uur", "5 uur", "36 uur"],
         antwoord=0,
         uitleg="6 heures par jour, 5 jours par semaine: zes uur per dag, vijf dagen per week, samen dertig uur."),
    dict(type="waarofniet",
         vraag="Het personeel moet niet betalen om op de camping te slapen.",
         antwoord=True,
         uitleg="Klopt. Le logement est gratuit, dans une tente pour le personnel."),
    dict(type="meerkeuze",
         vraag="Welke talen moet je zeker spreken voor de job aan het onthaal?",
         opties=["Frans", "Nederlands", "Engels", "Duits"],
         antwoord=[0, 1],
         uitleg="Tu dois parler français et néerlandais. Engels is mooi meegenomen, maar niet verplicht. Duits staat er niet in."),
    dict(type="invultekst",
         vraag="Tot welke datum kan je solliciteren?",
         antwoord=["15 april", "15 avril", "15/4", "15/04"],
         uitleg="Avant le 15 avril: vóór 15 april."),
    dict(type="meerkeuze",
         vraag="Wat moet je opsturen?",
         opties=["je cv en een korte motivatiebrief", "alleen een recente foto van jezelf", "je laatste rapport van school", "een toestemmingsbrief van je ouders"],
         antwoord=0,
         uitleg="Envoie ton CV et une courte lettre de motivation. Een lettre de motivation is een brief waarin je uitlegt waarom je de job wil."),
    dict(type="meerkeuze",
         vraag="Voor welke job solliciteert Thomas?",
         opties=["animator in de kinderclub", "onthaal en receptie", "hulp in de keuken", "kampleider van de camping"],
         antwoord=0,
         uitleg="Je voudrais travailler au club des enfants: hij wil bij de kinderclub werken, als animator."),
    dict(type="meerkeuze",
         vraag="Wat vertelt Thomas over zijn ervaring?",
         opties=[
             "Hij is al twee jaar monitor in een jeugdbeweging.",
             "Hij heeft vorige zomer al op een camping gewerkt.",
             "Hij heeft nog nooit met kinderen gewerkt.",
             "Hij werkt al twee jaar in een restaurant.",
         ],
         antwoord=0,
         uitleg="Depuis deux ans, je suis moniteur: sinds twee jaar is hij monitor. Depuis met een présent betekent dat hij het nu nog altijd is."),
    dict(type="meerkeuze",
         vraag="Wat kan Thomas nog meer voor de kinderen doen?",
         opties=["muziek maken met zijn gitaar", "veel spelletjes spelen", "kookles geven", "zwemles geven"],
         antwoord=[0, 1],
         uitleg="Je joue aussi de la guitare et je connais beaucoup de jeux. Aussi toont dat hij nog iets extra's aanbiedt."),
    dict(type="waarofniet",
         vraag="Thomas kan in augustus niet werken.",
         antwoord=True,
         uitleg="Klopt. Je ne pourrai pas travailler en août. Je pourrai is de futur van pouvoir."),
    dict(type="meerkeuze",
         vraag="Waarom kan Thomas in augustus niet werken?",
         opties=["Hij gaat op vakantie met zijn gezin.", "Hij moet naar school.", "Hij werkt dan in de jeugdbeweging.", "Hij moet studeren voor examens."],
         antwoord=0,
         uitleg="Parce que je pars en vacances avec ma famille. Parce que geeft de reden."),
    dict(type="meerkeuze",
         vraag="Is dat volgens de advertentie een probleem?",
         opties=[
             "Nee, je mag ook maar één maand werken.",
             "Ja, je moet de twee maanden werken.",
             "Ja, in augustus is de camping dicht.",
             "Dat staat niet in de advertentie.",
         ],
         antwoord=0,
         uitleg="Hier leg je de twee teksten naast elkaar. Thomas vraagt het, en het antwoord staat al in tekst A: tu peux aussi travailler un seul mois."),
    dict(type="meerkeuze",
         vraag="'Est-ce que c'est un problème ?' Wat doet Thomas met deze zin?",
         opties=["Hij stelt een vraag.", "Hij geeft een bevel.", "Hij bedankt de lezer.", "Hij geeft zijn mening."],
         antwoord=0,
         uitleg="Est-ce que vooraan en een vraagteken achteraan: het is een vraag. Hij wil weten of het erg is dat hij in augustus niet kan."),
    dict(type="waarofniet",
         vraag="Thomas spreekt mevrouw Henrard aan met tu.",
         antwoord=False,
         uitleg="Niet waar. Hij schrijft beleefd, met vous: votre annonce, vous trouverez, je vous remercie. De advertentie zelf gebruikt wel tu."),
    dict(type="meerkeuze",
         vraag="Welke beleefde zinnen staan in de mail?",
         opties=["Je vous remercie d'avance.", "Je voudrais travailler au club des enfants.", "Salut, ça va ?", "Envoie-moi ta réponse !"],
         antwoord=[0, 1],
         uitleg="Je vous remercie d'avance en je voudrais (de conditionnel) zijn beleefd. Salut en een bevel met tu passen niet in een sollicitatiemail."),
    dict(type="meerkeuze",
         vraag="Op welke dag kan Thomas op gesprek komen?",
         opties=["op woensdag", "op zaterdag", "op maandag", "elke dag"],
         antwoord=0,
         uitleg="Je suis libre pour un entretien le mercredi: op woensdag. Op zaterdagnamiddag is hij monitor."),
]

TEKST2 = """
Le mauvais train

Samedi dernier, Sarah avait rendez-vous avec sa cousine Emma à Bruxelles. Elles
voulaient aller ensemble à un concert. Sarah habite à Gand, et elle a pris le
train de 14 h 05.

Dans le train, elle a mis ses *écouteurs* et elle a écouté de la musique. Elle
était fatiguée, parce qu'elle a beaucoup étudié cette semaine pour ses examens.
Après quelques minutes, elle s'est endormie.

Quand elle s'est réveillée, le train était arrêté dans une gare. Sarah a
regardé par la fenêtre : « Liège-Guillemins ». Liège ! Elle n'a pas compris.
Elle a demandé à une dame à côté d'elle : « Pardon, madame, ce train ne va pas
à Bruxelles ? » La dame a souri : « Si, il est passé à Bruxelles il y a une
heure. »

Sarah a vite téléphoné à Emma. Emma a d'abord été *fâchée*, puis elle a ri.
« Tu es incroyable ! Le concert commence à 17 h 30. Prends le premier train
*dans l'autre sens*, je t'attends à la gare. »

Sarah est arrivée à Bruxelles à 17 h 05. Les deux cousines ont couru jusqu'à
la salle de concert. Elles sont arrivées juste à temps.

Dans le train du retour, ce soir-là, Sarah n'a pas fermé les yeux une seule
fois. Elle a mis une alarme sur son téléphone, *au cas où*.
"""

WOORDEN2 = [
    ("écouteurs", "oortjes"),
    ("fâchée", "boos"),
    ("dans l'autre sens", "in de andere richting, terug"),
    ("au cas où", "voor het geval dat"),
]

DEEL2 = [
    dict(type="meerkeuze",
         vraag="In welke stad woont Sarah?",
         opties=["in Gent", "in Brussel", "in Luik", "in Antwerpen"],
         antwoord=0,
         uitleg="Sarah habite à Gand. Gand is de Franse naam van Gent."),
    dict(type="meerkeuze",
         vraag="Waarom ging Sarah naar Brussel?",
         opties=["om met Emma naar een concert te gaan", "om in Brussel een examen af te leggen", "om er haar tante en oom te bezoeken", "om er een nieuwe gsm te gaan kopen"],
         antwoord=0,
         uitleg="Elles voulaient aller ensemble à un concert. Emma is haar nicht: sa cousine."),
    dict(type="invultekst",
         vraag="Hoe laat vertrok de trein van Sarah? Schrijf het uur zoals in de tekst.",
         antwoord=["14 h 05", "14h05", "14.05", "14:05"],
         uitleg="Elle a pris le train de 14 h 05."),
    dict(type="waarofniet",
         vraag="Sarah las een boek in de trein.",
         antwoord=False,
         uitleg="Niet waar. Ze luisterde naar muziek: elle a écouté de la musique."),
    dict(type="meerkeuze",
         vraag="Waarom was Sarah moe?",
         opties=["Ze had veel gestudeerd voor haar examens.", "Ze was laat gaan slapen na een feestje.", "Ze had de hele dag gewerkt.", "Ze was ziek."],
         antwoord=0,
         uitleg="Parce qu'elle a beaucoup étudié cette semaine pour ses examens. Parce que geeft de reden."),
    dict(type="meerkeuze",
         vraag="Waar werd Sarah wakker?",
         opties=["in Luik", "in Brussel", "in Gent", "in Namen"],
         antwoord=0,
         uitleg="Ze ziet het bord Liège-Guillemins: dat is het station van Luik."),
    dict(type="meerkeuze",
         vraag="'Si, il est passé à Bruxelles il y a une heure.' Wat bedoelt de dame?",
         opties=["De trein is al lang voorbij Brussel.", "De trein komt binnen een uur in Brussel aan.", "De trein rijdt niet naar Brussel.", "De trein is in Brussel gestopt met rijden."],
         antwoord=0,
         uitleg="Il y a une heure is een uur geleden. Si is ja op een ontkennende vraag: ja, de trein ging wel langs Brussel, maar dat is al een uur geleden."),
    dict(type="waarofniet",
         vraag="De dame naast Sarah wordt boos.",
         antwoord=False,
         uitleg="Niet waar. La dame a souri: ze glimlacht."),
    dict(type="meerkeuze",
         vraag="Hoe reageert Emma aan de telefoon?",
         opties=["eerst is ze boos", "daarna lacht ze", "ze begint te huilen", "ze hangt meteen op"],
         antwoord=[0, 1],
         uitleg="Emma a d'abord été fâchée, puis elle a ri. D'abord en puis geven de volgorde aan: eerst, daarna."),
    dict(type="meerkeuze",
         vraag="Wat moet Sarah volgens Emma doen?",
         opties=["de eerste trein terug nemen", "naar huis gaan", "in Luik blijven slapen", "een taxi nemen naar Brussel"],
         antwoord=0,
         uitleg="Prends le premier train dans l'autre sens: neem de eerste trein in de andere richting. Prends is een gebiedende wijs."),
    dict(type="invultekst",
         vraag="Hoe laat begint het concert? Schrijf het uur zoals in de tekst.",
         antwoord=["17 h 30", "17h30", "17.30", "17:30"],
         uitleg="Le concert commence à 17 h 30."),
    dict(type="meerkeuze",
         vraag="Waar wacht Emma op Sarah?",
         opties=["aan het station", "aan de concertzaal", "bij haar thuis", "in de trein"],
         antwoord=0,
         uitleg="Je t'attends à la gare: ik wacht op je aan het station."),
    dict(type="waarofniet",
         vraag="De twee nichten kwamen nog net op tijd voor het concert.",
         antwoord=True,
         uitleg="Klopt. Elles sont arrivées juste à temps."),
    dict(type="invultekst",
         vraag="Hoe laat kwam Sarah in Brussel aan? Schrijf het uur zoals in de tekst.",
         antwoord=["17 h 05", "17h05", "17.05", "17:05"],
         uitleg="Sarah est arrivée à Bruxelles à 17 h 05, vijfentwintig minuten voor het concert."),
    dict(type="meerkeuze",
         vraag="Wat doet Sarah op de terugweg?",
         opties=["Ze blijft wakker en zet een wekker.", "Ze slaapt opnieuw de hele weg naar huis.", "Ze belt haar mama.", "Ze luistert naar het concert."],
         antwoord=0,
         uitleg="Sarah n'a pas fermé les yeux une seule fois. Elle a mis une alarme: ze doet geen oog dicht, en ze zet toch een alarm voor de zekerheid."),
    dict(type="meerkeuze",
         vraag="Welke stukjes uit de tekst staan in de passé composé?",
         opties=["elle a pris", "elle s'est endormie", "elle était fatiguée", "Sarah habite"],
         antwoord=[0, 1],
         uitleg="De passé composé is een hulpwerkwoord (avoir of être) met een deelwoord: a pris, s'est endormie. Était is een imparfait en habite een présent."),
    dict(type="meerkeuze",
         vraag="'Emma a d'abord été fâchée, puis elle a ri.' Welk verband legt puis?",
         opties=["een volgorde in de tijd", "een oorzaak", "een tegenstelling", "een voorbeeld"],
         antwoord=0,
         uitleg="Puis betekent daarna. Het toont wat er na iets anders gebeurt."),
    dict(type="meerkeuze",
         vraag="'Elle était fatiguée.' Waarom staat était in de imparfait?",
         opties=["het beschrijft hoe ze zich voelde", "het is een korte, afgeronde handeling", "het gebeurt pas later", "het is een beleefde vraag"],
         antwoord=0,
         uitleg="Hoe iemand zich voelt of hoe iets eruitziet, is een beschrijving, en een beschrijving in het verleden staat in de imparfait."),
    dict(type="waarofniet",
         vraag="Sarah heeft uit haar fout geleerd.",
         antwoord=True,
         uitleg="Klopt. Op de terugweg doet ze geen oog dicht en zet ze een alarm, au cas où: voor het geval dat."),
    dict(type="meerkeuze",
         vraag="Welke titels passen ook bij dit verhaal?",
         opties=["Een dutje met gevolgen", "Een reis die anders liep dan gepland", "Een avond zonder muziek", "Sarah mist haar examen"],
         antwoord=[0, 1],
         uitleg="Sarah valt in slaap en rijdt te ver, dus de reis loopt anders dan gepland. Ze gaat wel naar het concert, en van een gemist examen is geen sprake."),
]
