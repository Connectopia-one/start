# -*- coding: utf-8 -*-
"""Begrijpend lezen: langere Franse teksten.

Toegevoegd op 28 november 2026, na de enquête van een tester die zelf Frans
geeft: er waren te weinig leesopdrachten. De vragen in "Een Franse tekst
analyseren" staan elk op een tekstje van een paar zinnen. Het examen Frans 1
(lezen en luisteren, niveau B1) legt je langere teksten voor, waarin je
verbanden moet leggen tussen alinea's, twee teksten moet vergelijken en moet
afleiden wat er niet letterlijk staat.

Daarom krijgt elk hoofdstuk hier één langere tekst, die bovenaan blijft staan
terwijl je de twintig vragen maakt (de leestekst van het hoofdstuk). Woorden
tussen sterretjes komen in de woordenlijst: daar tik je op voor de vertaling.

Deel 1: een informatief krantenartikel en een opiniestuk over hetzelfde
onderwerp.
Deel 2: een kort verhaal met een ik-verteller en een terugblik.

De teksten zijn zelf geschreven; de personen en de school zijn verzonnen.
"""

TEKST1 = """
Texte A — un article

Depuis la rentrée de septembre, les quatre cents élèves de l'Athénée des
Tilleuls, à Wavre, déposent leur téléphone dans un *casier* fermé à clé en
arrivant à l'école. Ils le récupèrent à 15 h 40, après le dernier cours. Même
pendant la récréation, l'écran reste éteint.

« Au début, j'étais furieuse », reconnaît Inès, 17 ans, élève de sixième. « Je
me demandais comment j'allais survivre sans mes messages. Aujourd'hui, je dois
admettre que les récréations sont plus vivantes : on parle, on joue aux cartes,
certains ont même ressorti un ballon. »

La direction avait pris cette décision après une enquête menée l'an dernier
auprès des élèves. Plus d'un sur trois avouait consulter son téléphone pendant
les cours, et un sur cinq disait avoir déjà été victime de moqueries sur les
réseaux sociaux pendant les heures d'école.

Les premiers résultats semblent encourageants. Selon le directeur, Philippe
Mertens, les professeurs signalent moins de *bavardages* et une meilleure
concentration. Le nombre de conflits dans la cour aurait diminué de moitié.
« Nous ne prétendons pas que le téléphone est le seul responsable », précise-t-il.
« Mais en l'enlevant, nous avons supprimé une source de distraction permanente. »

Tous ne partagent pas cet enthousiasme. Certains parents regrettent de ne plus
pouvoir *joindre* leur enfant en cas d'urgence, même si l'école rappelle que le
secrétariat reste disponible toute la journée. Quant aux professeurs de
sciences, ils ont dû adapter quelques leçons : les élèves utilisaient leur
téléphone pour mesurer, filmer ou chercher une information. L'école a donc
acheté une trentaine de tablettes, que les élèves empruntent pour un cours
précis.

Texte B — une opinion

Interdire, c'est facile. Éduquer, c'est plus difficile, mais c'est notre rôle.
Je comprends la direction de l'Athénée des Tilleuls : un élève qui regarde son
écran ne regarde pas le tableau. Pourtant, je pense que le problème n'est réglé
qu'en apparence. À 15 h 40, les élèves récupèrent leur téléphone, et personne
ne leur a appris à s'en servir *avec mesure*.

Le smartphone ne disparaîtra pas de leur vie. Plutôt que de le cacher dans un
casier, l'école devrait apprendre aux jeunes à reconnaître une fausse
information, à protéger leur vie privée et à *se déconnecter* quand ils le
décident eux-mêmes. Si l'on avait consacré à ces cours le temps passé à
organiser l'interdiction, on aurait peut-être obtenu des résultats plus
durables.

Sophie Lambert, psychologue scolaire
"""

WOORDEN1 = [
    ("casier", "een kluisje"),
    ("bavardages", "gebabbel, gepraat tijdens de les"),
    ("joindre", "hier: bereiken, contact krijgen met iemand"),
    ("avec mesure", "met mate"),
    ("se déconnecter", "offline gaan, het toestel wegleggen"),
]

DEEL1 = [
    dict(type="meerkeuze",
         vraag="Waarover gaat tekst A?",
         opties=[
             "over een school die de gsm's tijdens de schooldag wegsluit",
             "over een school die elke leerling een eigen tablet geeft",
             "over de gevaren van sociale media voor jongeren",
             "over een wet die gsm's verbiedt in alle Belgische scholen",
         ],
         antwoord=0,
         uitleg="Het onderwerp zeg je in enkele woorden. De eerste alinea zegt het al: de leerlingen leggen hun gsm 's morgens in een afgesloten kluisje en krijgen hem pas na de laatste les terug."),
    dict(type="meerkeuze",
         vraag="Wat is de hoofdgedachte van tekst A?",
         opties=[
             "Het gsm-verbod lijkt te werken, al is niet iedereen tevreden.",
             "Het gsm-verbod is mislukt en wordt volgend jaar afgeschaft.",
             "Leerkrachten willen dat de gsm opnieuw toegelaten wordt.",
             "De leerlingen gebruiken hun gsm nu ook thuis veel minder.",
         ],
         antwoord=0,
         uitleg="De hoofdgedachte is de boodschap van de hele tekst in één zin. Het artikel geeft eerst de goede resultaten (les premiers résultats semblent encourageants) en daarna de bezwaren (tous ne partagent pas cet enthousiasme)."),
    dict(type="invultekst",
         vraag="Hoe laat krijgen de leerlingen hun gsm terug? Schrijf het uur zoals in de tekst.",
         antwoord=["15 h 40", "15h40", "15.40", "15:40"],
         uitleg="Ils le récupèrent à 15 h 40, après le dernier cours. In het Frans schrijf je een uur vaak met een h ertussen."),
    dict(type="waarofniet",
         vraag="Tijdens de speeltijd mogen de leerlingen hun gsm even gebruiken.",
         antwoord=False,
         uitleg="Niet waar. Même pendant la récréation, l'écran reste éteint: zelfs tijdens de speeltijd blijft het scherm uit."),
    dict(type="meerkeuze",
         vraag="Hoe stond Inès eerst tegenover het verbod?",
         opties=["Ze was er woedend over.", "Ze vond het meteen een goed idee.", "Het kon haar niet schelen.", "Ze had er zelf om gevraagd."],
         antwoord=0,
         uitleg="Au début, j'étais furieuse: in het begin was ze woedend. Au début kondigt al aan dat haar mening later verandert."),
    dict(type="meerkeuze",
         vraag="Wat is er volgens Inès veranderd tijdens de speeltijd?",
         opties=["er wordt meer gepraat", "sommigen spelen weer met een bal", "er zijn meer ruzies", "de speeltijd duurt langer"],
         antwoord=[0, 1],
         uitleg="On parle, on joue aux cartes, certains ont même ressorti un ballon: ze praten, kaarten, en sommigen hebben zelfs weer een bal bovengehaald."),
    dict(type="invultekst",
         vraag="Hoeveel leerlingen telt de school? Schrijf het getal in cijfers.",
         antwoord=["400"],
         uitleg="Les quatre cents élèves de l'Athénée: quatre cents is vierhonderd."),
    dict(type="waarofniet",
         vraag="Eén op de vijf leerlingen zei al eens uitgelachen te zijn op sociale media tijdens de schooluren.",
         antwoord=True,
         uitleg="Klopt. Un sur cinq disait avoir déjà été victime de moqueries sur les réseaux sociaux pendant les heures d'école."),
    dict(type="meerkeuze",
         vraag="'La direction avait pris cette décision après une enquête.' Waarom staat avait pris in de plus-que-parfait?",
         opties=[
             "De beslissing viel vóór wat er nu gebeurt.",
             "Het is een gewoonte die elk jaar terugkomt.",
             "De beslissing moet nog genomen worden.",
             "Het is een beleefde manier om iets te vragen.",
         ],
         antwoord=0,
         uitleg="De plus-que-parfait plaatst iets vóór een ander moment in het verleden. Het verbod geldt sinds september; de beslissing was al eerder genomen, na de bevraging van vorig jaar."),
    dict(type="meerkeuze",
         vraag="Wat zegt het artikel over de ruzies op de speelplaats?",
         opties=["Er zouden er half zoveel zijn.", "Er zijn er evenveel als vroeger.", "Ze zijn helemaal verdwenen.", "Er zijn er dubbel zoveel."],
         antwoord=0,
         uitleg="Le nombre de conflits dans la cour aurait diminué de moitié: met de helft gedaald. De conditionnel aurait diminué toont dat het artikel dat cijfer van de directeur overneemt en het niet zelf nagaat."),
    dict(type="meerkeuze",
         vraag="'Nous ne prétendons pas que le téléphone est le seul responsable.' Wat bedoelt de directeur?",
         opties=[
             "De gsm is niet de enige oorzaak van de problemen.",
             "De gsm heeft niets met de problemen te maken.",
             "De leerlingen zijn zelf verantwoordelijk voor hun gsm.",
             "De school is verantwoordelijk voor elke gsm.",
         ],
         antwoord=0,
         uitleg="Hij beweert niet dat de gsm de enige schuldige is, maar wel een bron van afleiding (mais en l'enlevant, nous avons supprimé une source de distraction)."),
    dict(type="meerkeuze",
         vraag="Welke bezwaren tegen het verbod noemt tekst A?",
         opties=[
             "ouders kunnen hun kind niet bereiken bij nood",
             "sommige lessen wetenschappen moesten aangepast worden",
             "de kluisjes kosten de school veel te veel geld",
             "de leerlingen komen 's morgens later op school aan",
         ],
         antwoord=[0, 1],
         uitleg="De vijfde alinea noemt twee bezwaren: ouders die hun kind bij een noodgeval niet meer kunnen bereiken, en lessen wetenschappen waarin de gsm gebruikt werd om te meten, te filmen of op te zoeken."),
    dict(type="invultekst",
         vraag="Hoeveel tablets kocht de school ongeveer? Schrijf het getal in cijfers.",
         antwoord=["30"],
         uitleg="Une trentaine de tablettes: een dertigtal. De uitgang -aine geeft een ongeveer-getal: une dizaine, une vingtaine, une trentaine."),
    dict(type="meerkeuze",
         vraag="'Quant aux professeurs de sciences, ...' Wat doet quant aux in deze zin?",
         opties=[
             "het richt de aandacht op een volgende groep",
             "het geeft de oorzaak van wat ervoor staat",
             "het trekt een besluit uit de hele tekst",
             "het spreekt de vorige zin tegen",
         ],
         antwoord=0,
         uitleg="Quant à betekent wat ... betreft. Na de ouders komt nu een tweede groep aan bod: de leerkrachten wetenschappen."),
    dict(type="waarofniet",
         vraag="Tekst B is geschreven door de directeur van de school.",
         antwoord=False,
         uitleg="Niet waar. Onder tekst B staat Sophie Lambert, psychologue scolaire: een schoolpsychologe, niet de directeur."),
    dict(type="meerkeuze",
         vraag="Wat is de bedoeling van tekst B?",
         opties=[
             "overtuigen dat leren omgaan met de gsm beter is",
             "informeren over de cijfers van het verbod",
             "uitleggen hoe het kluisjessysteem werkt",
             "vertellen wat de leerlingen ervan vinden",
         ],
         antwoord=0,
         uitleg="Tekst B is een opiniestuk. De schrijfster geeft argumenten om de lezer te overtuigen: éduquer, c'est plus difficile, mais c'est notre rôle."),
    dict(type="meerkeuze",
         vraag="'Pourtant, je pense que le problème n'est réglé qu'en apparence.' Wat bedoelt de schrijfster?",
         opties=[
             "Het probleem lijkt opgelost, maar is het niet echt.",
             "Het probleem is helemaal opgelost.",
             "Het probleem was er eigenlijk nooit.",
             "Het probleem wordt pas na de schooldag opgelost.",
         ],
         antwoord=0,
         uitleg="Ne ... que betekent alleen maar: het probleem is alleen in schijn opgelost. Ze legt meteen uit waarom: om 15.40 uur krijgen de leerlingen hun gsm terug, en niemand heeft hun geleerd er met mate mee om te gaan."),
    dict(type="meerkeuze",
         vraag="Wat zou de school volgens tekst B de jongeren moeten aanleren?",
         opties=["valse informatie herkennen", "hun privacy beschermen", "hun gsm sneller gebruiken", "meer berichten sturen"],
         antwoord=[0, 1],
         uitleg="Reconnaître une fausse information, protéger leur vie privée et se déconnecter: valse informatie herkennen, hun privéleven beschermen en zelf beslissen wanneer ze offline gaan."),
    dict(type="waarofniet",
         vraag="De schrijfster van tekst B begrijpt waarom de school het verbod invoerde.",
         antwoord=True,
         uitleg="Klopt. Je comprends la direction: un élève qui regarde son écran ne regarde pas le tableau. Ze begrijpt het, maar vindt een andere aanpak beter."),
    dict(type="meerkeuze",
         vraag="'Si l'on avait consacré à ces cours le temps passé à organiser l'interdiction, on aurait peut-être obtenu des résultats plus durables.' Wat drukt deze zin uit?",
         opties=[
             "dat een andere aanpak achteraf beter had kunnen zijn",
             "dat de school die lessen volgend jaar zal geven",
             "dat de school die lessen al gegeven heeft",
             "dat het verbod zeker zal mislukken",
         ],
         antwoord=0,
         uitleg="Si met een plus-que-parfait en een conditionnel passé gaat over wat er had kunnen gebeuren, maar niet gebeurd is. Met peut-être blijft ze voorzichtig."),
]

TEKST2 = """
Le carnet bleu

Le jour où nous avons vidé la maison de ma grand-mère, il pleuvait sans arrêt.
Mes parents emballaient la vaisselle dans des cartons, et moi, on m'avait
envoyé au *grenier*, « parce que tu es jeune et que tu n'as pas peur de la
poussière ». Merci, papa.

Là-haut, entre une machine à coudre et une pile de journaux jaunis, j'ai
trouvé une petite valise. Elle n'était pas fermée. À l'intérieur, il y avait
un carnet bleu, couvert d'une écriture fine que je n'ai pas reconnue tout de
suite.

C'était le journal de ma grand-mère. Elle l'avait écrit en 1961, l'année de
ses dix-sept ans. Je me suis assis sur le plancher et j'ai commencé à lire.
Elle y racontait qu'elle voulait devenir pilote, qu'elle avait déjà économisé
de l'argent pour ses premières leçons, et que son père trouvait ce projet
« ridicule pour une fille ».

Je connaissais ma grand-mère comme une femme calme, qui faisait des
confitures et des *mots croisés*. Jamais elle ne m'avait parlé d'avions. Page
après page, je découvrais une autre personne : *têtue*, drôle, parfois en
colère.

Les dernières pages dataient de l'hiver. Elle y écrivait simplement : « Papa
a dit non. J'ai donné l'argent à Maman pour la maison. Tant pis. » Après, plus
rien. Le reste du carnet était blanc.

Quand je suis descendu, ma mère m'a regardé : « Tu en as mis, du temps ! Tu
t'es endormi là-haut ? » Je lui ai montré le carnet. Elle l'a feuilleté
longtemps, sans rien dire. Puis elle a souri tristement : « Elle m'a toujours
dit de faire ce que je voulais. Maintenant, je comprends pourquoi. »

Ce soir-là, j'ai *glissé* le carnet dans mon sac. L'été prochain, j'ai
l'intention de m'inscrire à un cours de *vol à voile*. Je n'en ai encore
parlé à personne.
"""

WOORDEN2 = [
    ("grenier", "de zolder"),
    ("mots croisés", "kruiswoordraadsels"),
    ("têtue", "koppig"),
    ("glissé", "van glisser: hier stilletjes ergens in steken"),
    ("vol à voile", "zweefvliegen"),
]

DEEL2 = [
    dict(type="meerkeuze",
         vraag="Wie vertelt dit verhaal?",
         opties=["een kleinzoon, in de ik-vorm", "de grootmoeder zelf", "de moeder van de verteller", "een verteller die over iedereen alles weet"],
         antwoord=0,
         uitleg="Het verhaal staat in de ik-vorm, en de ik heeft het over ma grand-mère. Het is een jongen: je me suis assis, je suis descendu, zonder e."),
    dict(type="meerkeuze",
         vraag="Waarom moet de verteller naar de zolder?",
         opties=[
             "Volgens zijn vader is hij jong en niet bang voor stof.",
             "Hij wil zelf in alle rust de oude spullen bekijken.",
             "Zijn grootmoeder had hem dat vroeger al eens gevraagd.",
             "Hij zoekt een valies die hij daar vroeger verloor.",
         ],
         antwoord=0,
         uitleg="On m'avait envoyé au grenier, « parce que tu es jeune et que tu n'as pas peur de la poussière »: dat zei zijn vader, zoals het zinnetje erna toont."),
    dict(type="meerkeuze",
         vraag="'Merci, papa.' Hoe bedoelt de verteller dat?",
         opties=["ironisch: hij is er niet echt blij mee", "gemeend: hij is zijn vader dankbaar", "als vraag aan zijn vader", "als groet voor zijn vader vertrekt"],
         antwoord=0,
         uitleg="Wie in de regen naar een stoffige zolder gestuurd wordt, bedankt niet echt. Hij zegt het omgekeerde van wat hij bedoelt: dat is ironie."),
    dict(type="invultekst",
         vraag="In welk jaar schreef de grootmoeder haar dagboek? Schrijf het jaartal in cijfers.",
         antwoord=["1961"],
         uitleg="Elle l'avait écrit en 1961, l'année de ses dix-sept ans."),
    dict(type="invultekst",
         vraag="Hoe oud was de grootmoeder toen ze het dagboek schreef? Schrijf het getal in cijfers.",
         antwoord=["17"],
         uitleg="L'année de ses dix-sept ans: het jaar waarin ze zeventien werd."),
    dict(type="meerkeuze",
         vraag="Wat wilde de grootmoeder als jong meisje worden?",
         opties=["piloot", "lerares", "naaister", "journaliste"],
         antwoord=0,
         uitleg="Elle y racontait qu'elle voulait devenir pilote. De naaimachine op de zolder is een afleider: daarover staat niets in het dagboek."),
    dict(type="waarofniet",
         vraag="De vader van de grootmoeder steunde haar plan.",
         antwoord=False,
         uitleg="Niet waar. Son père trouvait ce projet « ridicule pour une fille »: hij vond het belachelijk voor een meisje."),
    dict(type="meerkeuze",
         vraag="Hoe zag de verteller zijn grootmoeder vóór hij het dagboek las?",
         opties=["als een rustige vrouw", "als iemand die confituur maakte", "als een avonturierster", "als een strenge vrouw"],
         antwoord=[0, 1],
         uitleg="Je connaissais ma grand-mère comme une femme calme, qui faisait des confitures et des mots croisés. Van avontuur of strengheid is geen sprake."),
    dict(type="meerkeuze",
         vraag="'Jamais elle ne m'avait parlé d'avions.' Wat leer je hieruit?",
         opties=[
             "Ze heeft haar droom nooit aan hem verteld.",
             "Ze heeft altijd een hekel gehad aan vliegtuigen.",
             "Hij wilde nooit iets over vliegtuigen horen.",
             "Ze heeft hem alles over haar jeugd verteld.",
         ],
         antwoord=0,
         uitleg="Jamais vooraan in de zin legt de nadruk: nooit had ze het over vliegtuigen gehad. Haar droom bleef een geheim, tot hij het dagboek vond."),
    dict(type="meerkeuze",
         vraag="Welke kanten van zijn grootmoeder ontdekt de verteller in het dagboek?",
         opties=["grappig", "soms boos", "verlegen", "altijd kalm"],
         antwoord=[0, 1],
         uitleg="Je découvrais une autre personne : têtue, drôle, parfois en colère. Drôle is grappig, parfois en colère is soms boos. Altijd kalm is net hoe hij haar vroeger kende."),
    dict(type="waarofniet",
         vraag="Na de laatste bladzijden over de winter schreef de grootmoeder niets meer in het dagboek.",
         antwoord=True,
         uitleg="Klopt. Après, plus rien. Le reste du carnet était blanc: de rest van het schrift was leeg."),
    dict(type="meerkeuze",
         vraag="Wat deed de grootmoeder met het geld dat ze gespaard had?",
         opties=[
             "Ze gaf het aan haar moeder voor het huishouden.",
             "Ze betaalde er toch haar eerste vlieglessen mee.",
             "Ze kocht er een naaimachine mee.",
             "Ze bewaarde het in de valies.",
         ],
         antwoord=0,
         uitleg="J'ai donné l'argent à Maman pour la maison: ze gaf het geld aan haar moeder, voor het gezin."),
    dict(type="meerkeuze",
         vraag="'Tant pis.' Wat zegt dat over hoe de grootmoeder zich toen voelde?",
         opties=["Ze legt zich er met spijt bij neer.", "Ze is opgelucht dat het voorbij is.", "Ze is van plan om toch te gaan vliegen.", "Ze lacht met haar eigen droom."],
         antwoord=0,
         uitleg="Tant pis betekent jammer dan. Na die woorden schrijft ze niets meer: ze geeft haar droom op, ook al doet het pijn."),
    dict(type="invultekst",
         vraag="'Je lui ai montré le carnet.' Naar wie verwijst lui?",
         antwoord=["zijn moeder", "de moeder", "moeder", "mama", "zijn mama"],
         uitleg="De zin ervoor gaat over ma mère, die hem aankijkt en iets vraagt. Lui is het meewerkend voorwerp: hij toont het schrift aan haar."),
    dict(type="meerkeuze",
         vraag="'Tu en as mis, du temps ! Tu t'es endormi là-haut ?' Wat bedoelt de moeder?",
         opties=["Hij is lang weggebleven.", "Hij ziet er moe uit.", "Hij heeft te veel meegenomen.", "Hij moet gaan slapen."],
         antwoord=0,
         uitleg="Mettre du temps is lang doen over iets. Met de vraag of hij in slaap gevallen is, plaagt ze hem omdat hij zo lang boven bleef."),
    dict(type="waarofniet",
         vraag="De moeder reageert eerst met veel woorden op het dagboek.",
         antwoord=False,
         uitleg="Niet waar. Elle l'a feuilleté longtemps, sans rien dire: ze bladert er lang in zonder iets te zeggen."),
    dict(type="meerkeuze",
         vraag="'Elle m'a toujours dit de faire ce que je voulais. Maintenant, je comprends pourquoi.' Wat begrijpt de moeder nu?",
         opties=[
             "Zij mocht niet hetzelfde verliezen als haar moeder.",
             "Haar moeder vond dromen eigenlijk niet zo belangrijk.",
             "Haar moeder wilde absoluut dat zij piloot werd.",
             "Haar moeder bleef altijd boos op haar eigen vader.",
         ],
         antwoord=0,
         uitleg="Dit staat er niet letterlijk; je leidt het af. De grootmoeder moest zelf haar droom opgeven, en daarom zei ze haar dochter altijd dat ze moest doen wat ze wilde."),
    dict(type="meerkeuze",
         vraag="Wat is de grote verandering bij de verteller op het einde?",
         opties=["Hij wil zelf leren vliegen.", "Hij wil het huis van zijn grootmoeder kopen.", "Hij wil een boek over zijn grootmoeder schrijven.", "Hij wil nooit meer naar de zolder."],
         antwoord=0,
         uitleg="Hij wil zich inschrijven voor een cursus, en hij neemt het schrift mee. Hij pakt de droom van zijn grootmoeder op."),
    dict(type="waarofniet",
         vraag="Het verhaal speelt zich af op een regenachtige dag.",
         antwoord=True,
         uitleg="Klopt. De eerste zin zegt: il pleuvait sans arrêt, het regende zonder ophouden."),
    dict(type="meerkeuze",
         vraag="Welke boodschap past bij dit verhaal?",
         opties=[
             "Een droom kan doorgegeven worden aan een volgende generatie.",
             "Mensen kunnen meer zijn dan wat je van hen ziet.",
             "Je moet altijd luisteren naar wat je ouders zeggen.",
             "Oude spullen van vroeger gooi je best meteen weg.",
         ],
         antwoord=[0, 1],
         uitleg="De kleinzoon ontdekt een andere kant van zijn grootmoeder, en haar droom leeft verder in hem. Luisteren naar je ouders is net wat haar droom kostte."),
]
