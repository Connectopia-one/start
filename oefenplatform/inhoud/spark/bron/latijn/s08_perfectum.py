# -*- coding: utf-8 -*-
from _b import *

TITEL = "Perfectum en stamtijden: de Romeinse goden"
BRON = EIGEN + " Over de Romeinse godsdienst: M. Beard, J. North en S. Price, Religions of Rome (Cambridge, 1998)."
INLEIDING = ("Waar gaat het over? Je leert het perfectum, de tijd voor iets wat gebeurd en af is: hij heeft gewandeld, hij wandelde. "
             "Daarvoor heb je de stamtijden van een werkwoord nodig. Het tekstje gaat over een bezoek aan de tempel van Minerva en over de huisgoden.")
UITLEG = ("Uitgangen van het perfectum: -i, -isti, -it, -imus, -istis, -erunt. amavi = ik heb liefgehad, amavisti, amavit, amavimus, amavistis, amaverunt.\n\n"
          "De perfectumstam vind je in de stamtijden. Een woordenlijst geeft vier vormen: praesens, infinitief, perfectum en participium perfectum.\n"
          "amo, amare, amavi, amatum (houden van)\n"
          "moneo, monere, monui, monitum (waarschuwen)\n"
          "rego, regere, rexi, rectum (besturen)\n"
          "capio, capere, cepi, captum (nemen)\n"
          "audio, audire, audivi, auditum (horen)\n"
          "Ook: video, videre, vidi (zien); do, dare, dedi (geven); facio, facere, feci (maken, doen); pono, ponere, posui (plaatsen).\n"
          "esse: fui (ik ben geweest). posse: potui (ik heb gekund).\n\n"
          "Imperfectum of perfectum? Het imperfectum vertelt wat bezig was of vaak gebeurde. Het perfectum vertelt wat één keer gebeurde en af is.")
TEKST = ("Romani multos deos colebant. Iuppiter rex deorum erat, Iuno regina, Minerva dea sapientiae. "
         "Heri Cornelia cum matre ad templum Minervae ambulavit. Mater donum portavit. In templo Cornelia statuam deae vidit. "
         "Mater deam oravit: 'Minerva, filiam meam bene doce!' Deinde mater donum in ara posuit. "
         "Domi Cornelia Laribus cibum dedit, nam Lares deos familiae putabant. Vesperi pater narravit: 'Hodie in foro fui. Ibi multi homines Iovi sacrificium fecerunt.'")
WOORDEN = Wl(
    ("deos", "van deus, de god"),
    ("colebant", "vereerden (colere)"),
    ("rex", "de koning"),
    ("regina", "de koningin"),
    ("sapientiae", "van sapientia, de wijsheid"),
    ("templum", "de tempel"),
    ("statuam", "van statua, het beeld"),
    ("oravit", "bad tot, smeekte (orare)"),
    ("bene", "goed"),
    ("doce", "onderwijs!, leer!"),
    ("ara", "het altaar"),
    ("Domi", "thuis"),
    ("Laribus", "aan de Lares, de huisgoden"),
    ("nam", "want"),
    ("putabant", "beschouwden als (putare)"),
    ("Vesperi", "'s avonds"),
    ("Iovi", "aan Iuppiter"),
    ("sacrificium", "het offer"),
)
VRAGEN = [
    mk("Wat is de uitgang van het perfectum bij zij?", ["-erunt", "-istis", "-imus", "-isti"], 0,
       "-i, -isti, -it, -imus, -istis, -erunt. Amaverunt: zij hebben liefgehad."),
    mk("Wat betekent amavisti?", ["jij hebt liefgehad", "jij hield van", "jij zal houden van", "jullie hebben liefgehad"], 0,
       "-isti is de uitgang van jij in het perfectum."),
    koppel("Koppel het werkwoord aan zijn perfectum.",
           [["amare", "amavi"], ["monere", "monui"], ["regere", "rexi"], ["capere", "cepi"], ["audire", "audivi"]],
           ["regui"],
           "Regui bestaat niet: het perfectum van regere is rexi. Daarom leer je de stamtijden van buiten."),
    tabel("Klopt deze stamtijd?",
          [("video, videre, vidi", J), ("do, dare, dedi", J), ("facio, facere, feci", J), ("pono, ponere, ponavi", F), ("sum, esse, eram", F), ("possum, posse, possui", F)],
          "Ponere heeft posui, esse heeft fui (eram is imperfectum) en posse heeft potui."),
    sorteer("Imperfectum of perfectum?", ["imperfectum", "perfectum"],
            [["colebant", "imperfectum"], ["ambulavit", "perfectum"], ["erat", "imperfectum"], ["vidit", "perfectum"], ["putabant", "imperfectum"], ["fecerunt", "perfectum"]],
            "Het imperfectum heeft -ba- (behalve erat van esse). Het perfectum heeft een eigen stam en de uitgangen -i, -isti, -it."),
    mk("Wat is het grondwoord van vidit?", ["videre", "vivere", "vincere", "dividere"], 0,
       "Vidit is perfectum van video, videre, vidi: zien. Cornelia zag het beeld van de godin."),
    mk("Wat is het grondwoord van posuit?", ["ponere", "posse", "portare", "putare"], 0,
       "Pono, ponere, posui: plaatsen, leggen. Posuit lijkt op posse, maar posse heeft potui."),
    keuze("Romani multos deos colebant staat in het [[*imperfectum|perfectum|futurum]], omdat het iets is wat de Romeinen [[*altijd deden|één keer deden|nog zullen doen]].",
          "Het imperfectum vertelt wat vaak of lang gebeurde. Het bezoek aan de tempel gebeurde één keer: daarom ambulavit, in het perfectum."),
    koppel("Koppel de god aan wat hij of zij is.",
           [["Iuppiter", "koning van de goden"], ["Iuno", "koningin van de goden"], ["Minerva", "godin van de wijsheid"], ["Lares", "beschermgoden van het huis"]],
           ["god van de zee"],
           "De god van de zee is Neptunus. Hij staat niet in de tekst."),
    mk("Wat vraagt de moeder aan Minerva?", ["dat ze haar dochter goed onderwijst", "dat ze haar man in de oorlog beschermt", "dat ze de familie een goede oogst geeft", "dat ze het huis tegen dieven bewaakt"], 0,
       "Minerva, filiam meam bene doce: Minerva, onderwijs mijn dochter goed. Minerva is de godin van de wijsheid."),
    tabel("Klopt dit volgens de tekst?",
          [("Cornelia ging met haar moeder naar de tempel.", J), ("De moeder legde een geschenk op het altaar.", J), ("Cornelia gaf thuis voedsel aan de Lares.", J),
           ("Cornelia zag in de tempel Iuppiter zelf.", F), ("De vader was in de tempel van Minerva.", F), ("De Lares waren goden van de zee.", F)],
          "Cornelia zag een beeld van de godin (statuam deae). De vader was op het forum. De Lares waren goden van de familie."),
    mk("Wat betekent Hodie in foro fui?", ["Vandaag ben ik op het forum geweest.", "Vandaag ga ik naar het forum.", "Vandaag was ik vaak op het forum.", "Vandaag zal ik op het forum zijn."], 0,
       "Fui is perfectum van esse: ik ben geweest."),
    mk("Wat deden veel mensen volgens de vader op het forum?", ["Ze brachten een offer aan Iuppiter.", "Ze bouwden een nieuwe tempel voor Iuppiter.", "Ze vierden de verjaardag van Minerva.", "Ze kochten beelden van de goden."], 0,
       "Multi homines Iovi sacrificium fecerunt: veel mensen brachten Iuppiter een offer. Iovi is de datief van Iuppiter."),
    sleep("Vul het perfectum in: Heri Cornelia statuam [[vidit]]. Mater donum [[posuit]].",
          ["videt", "ponit"],
          "Heri (gisteren) en een afgeronde handeling: perfectum. Videt en ponit zijn praesens."),
    mk("Welke vorm is perfectum, wij, van audire?", ["audivimus", "audiebamus", "audiemus", "audimus"], 0,
       "Audivi, audivisti, audivit, audivimus. Audiebamus is imperfectum, audiemus futurum en audimus praesens."),
    mk("Waarom staan er vier vormen bij een werkwoord in de woordenlijst?", ["Zo vind je de stam van alle tijden.", "Omdat elk werkwoord vier betekenissen heeft.", "Omdat er vier vervoegingen bestaan.", "Zo weet je hoe je het woord uitspreekt."], 0,
       "Met praesens, infinitief, perfectum en participium perfectum kan je alle vormen van een werkwoord herkennen."),
    mk("Wat betekent dedit in Cornelia Laribus cibum dedit?", ["ze gaf", "ze geeft", "ze zal geven", "ze gaf altijd"], 0,
       "Do, dare, dedi: dedit is perfectum, ze gaf. Altijd geven zou een imperfectum zijn: dabat."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["rex", "regeren"], ["statua", "standbeeld"], ["sapientia", "Sapiens (Homo sapiens)"], ["sacrificium", "het Engelse sacrifice (offer)"]],
           ["vriend"],
           "Vriend komt niet uit het Latijn; het Latijnse woord is amicus. Bij standbeeld zie je de stam stare (staan)."),
    mk("Wie waren de Lares?", ["beschermgoden van huis en familie", "priesters die in de grote tempel offerden", "beelden van de keizers op het forum van Rome", "slaven die elke dag voor de tempel zorgden"], 0,
       "Elk Romeins huis had een lararium, een kastje met beeldjes van de Lares. De familie gaf hun dagelijks wat voedsel."),
    open_("Vergelijk hoe de Romeinen hun goden vereerden met een godsdienst of traditie die jij kent.",
          "De Romeinen hadden veel goden, elk met een eigen taak. Ze brachten offers in tempels en gaven thuis voedsel aan de huisgoden. Ook nu bidden mensen, branden ze een kaarsje of hebben ze thuis een plekje met beelden of foto's.",
          "Er is geen enkel juist antwoord. Noem één gelijkenis en één verschil."),
]
