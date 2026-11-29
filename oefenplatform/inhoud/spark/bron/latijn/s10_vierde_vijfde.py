# -*- coding: utf-8 -*-
from _b import *

TITEL = "De vierde en vijfde verbuiging (fructus, res): aquaducten en wegen"
BRON = EIGEN + " Over de aquaducten van Rome: Frontinus, De aquaeductu (rond 97 na Christus), en A. T. Hodge, Roman Aqueducts and Water Supply (Londen, 2002)."
INLEIDING = ("Waar gaat het over? Je leert de laatste twee verbuigingen: fructus (de vrucht, de opbrengst) en res (de zaak, het ding). "
             "Het tekstje gaat over de aquaducten en de wegen, twee grote bouwwerken van de Romeinen.")
UITLEG = ("Vierde verbuiging, model fructus (mannelijk): fructus, fructus, fructui, fructum, fructu. Meervoud: fructus, fructuum, fructibus, fructus, fructibus.\n"
          "Zo gaan ook exercitus (het leger), aquaeductus (het aquaduct), portus (de haven) en manus (de hand, vrouwelijk).\n\n"
          "Vijfde verbuiging, model res (vrouwelijk): res, rei, rei, rem, re. Meervoud: res, rerum, rebus, res, rebus.\n"
          "Zo gaan ook dies (de dag) en spes (de hoop).\n\n"
          "Let op: fructus kan vier naamvallen zijn (nominatief en genitief enkelvoud, nominatief en accusatief meervoud). Res kan ook nominatief of accusatief meervoud zijn. "
          "De zin beslist. Res betekent eigenlijk alles: een ding, een zaak, een gebeurtenis. Res publica is de staat, de republiek.")
TEKST = ("Romani multos aquaeductus aedificaverunt. Aquaeductus aquam ex montibus in urbem portabat. Aquaeductus magna res erat. "
         "Multos dies et multos menses servi et fabri laborabant. Manibus lapides portabant. "
         "Aqua per aquaeductum in urbem fluebat. In urbe aqua in fontes et thermas fluebat. "
         "Romani etiam vias aedificaverunt. Per vias exercitus et mercatores in omnes partes imperii ambulabant. "
         "Viae et aquaeductus fructus laboris erant.")
WOORDEN = Wl(
    ("aedificaverunt", "hebben gebouwd (aedificare)"),
    ("montibus", "de bergen (mons, montis)"),
    ("urbem", "de stad (urbs, urbis)"),
    ("menses", "de maanden (mensis)"),
    ("fabri", "de vaklui, de bouwvakkers (faber)"),
    ("laborabant", "werkten (laborare)"),
    ("Manibus", "met de handen (manus)"),
    ("lapides", "de stenen (lapis, lapidis)"),
    ("per", "door, langs (met accusatief)"),
    ("fluebat", "stroomde (fluere)"),
    ("fontes", "de fonteinen (fons, fontis)"),
    ("exercitus", "het leger"),
    ("omnes partes", "alle delen"),
    ("imperii", "van het rijk (imperium)"),
    ("laboris", "van het werk (labor, laboris)"),
)
VRAGEN = [
    mk("Wat is de genitief enkelvoud van fructus?", ["fructus", "fructi", "fructum", "fructuum"], 0,
       "Bij de vierde verbuiging is de genitief enkelvoud gelijk aan de nominatief: fructus, fructus."),
    mk("Wat is de accusatief enkelvoud van res?", ["rem", "rei", "re", "res"], 0,
       "Res, rei, rei, rem, re. Rem is de accusatief."),
    tabel("Klopt deze vorm?",
          [("rerum is genitief meervoud van res.", J), ("fructibus is datief of ablatief meervoud van fructus.", J), ("manu is ablatief enkelvoud van manus.", J),
           ("rei is accusatief enkelvoud van res.", F), ("fructum is genitief enkelvoud van fructus.", F), ("dies kan alleen enkelvoud zijn.", F)],
          "Rei is genitief of datief, fructum is accusatief en dies kan ook meervoud zijn: multos dies, vele dagen."),
    sorteer("Vierde of vijfde verbuiging?", ["vierde (fructus)", "vijfde (res)"],
            [["exercitus", "vierde (fructus)"], ["dies", "vijfde (res)"], ["manus", "vierde (fructus)"], ["spes", "vijfde (res)"], ["portus", "vierde (fructus)"], ["aquaeductus", "vierde (fructus)"]],
            "Woorden op -us met een genitief op -us horen bij de vierde verbuiging. Woorden op -es met een genitief op -ei bij de vijfde."),
    mk("Welk woord gaat NIET zoals fructus?", ["servus", "exercitus", "portus", "manus"], 0,
       "Servus gaat zoals avus: servus, servi. De andere hebben een genitief op -us."),
    keuze("In Viae et aquaeductus fructus laboris erant is fructus [[*nominatief meervoud|genitief enkelvoud|accusatief meervoud]], want het is [[*naamwoordelijk gezegde bij een meervoudig onderwerp|lijdend voorwerp van erant|een genitief bij laboris]].",
          "De wegen en aquaducten waren de vruchten van het werk. Erant is meervoud, dus ook het gezegde."),
    mk("Wat deed een aquaduct?", ["Het bracht water uit de bergen naar de stad.", "Het voerde regenwater uit de stad naar zee.", "Het hield het water van de rivier tegen.", "Het pompte water van de stad naar de bergen."], 0,
       "Aquaeductus aquam ex montibus in urbem portabat: het droeg water van de bergen naar de stad. Het water stroomde door de zwaartekracht, heel licht hellend."),
    mk("Waarmee droegen de arbeiders de stenen?", ["met hun handen", "met karren", "met paarden", "met boten"], 0,
       "Manibus lapides portabant: met de handen. Manibus is ablatief meervoud van manus, een ablatief van middel."),
    tabel("Klopt dit volgens de tekst?",
          [("Het bouwen duurde vele dagen en maanden.", J), ("In de stad stroomde het water naar fonteinen en thermen.", J), ("Ook het leger gebruikte de wegen.", J),
           ("Enkel slaven bouwden de aquaducten.", F), ("De Romeinen bouwden maar één aquaduct.", F), ("Het water kwam uit de zee.", F)],
          "Servi et fabri: slaven en vaklui. Multos aquaeductus: veel aquaducten. Het water kwam ex montibus, uit de bergen."),
    mk("Wie reisden er over de wegen volgens de tekst?", ["het leger en kooplui", "enkel de keizer", "enkel de slaven", "pelgrims naar Rome"], 0,
       "Per vias exercitus et mercatores ambulabant. Exercitus is hier nominatief enkelvoud (vierde verbuiging): het leger."),
    mk("Wat betekent res publica?", ["de staat", "het openbare bad", "de markt", "de wet"], 0,
       "Letterlijk: de openbare zaak. Ons woord republiek komt ervan."),
    sleep("Vul in: Servi lapides [[manibus]] portabant. Aquaeductus magna [[res]] erat.",
          ["manus", "rem"],
          "Waarmee? Ablatief manibus. Magna res is naamwoordelijk gezegde: nominatief res."),
    mk("Hoe vertaal je multos dies?", ["vele dagen", "op vele dagen", "van vele dagen", "op één dag"], 0,
       "Multos dies is accusatief meervoud. Hier zegt het hoelang: vele dagen lang."),
    mk("Welke vorm van res past: Romani multas ... aedificaverunt (de Romeinen bouwden veel dingen)?", ["res", "rerum", "rebus", "rei"], 0,
       "Lijdend voorwerp, meervoud: accusatief res. Bij res zijn nominatief en accusatief meervoud gelijk aan de nominatief enkelvoud."),
    mk("Wat is de ablatief enkelvoud van dies?", ["die", "diei", "diem", "dies"], 0,
       "Dies gaat zoals res: dies, diei, diei, diem, die. Hoc die: op deze dag."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["manus", "manueel"], ["fructus", "fruit"], ["portus", "Porto"], ["dies", "dag-, zoals in het Engelse diary"]],
           ["huis"],
           "Huis is een Germaans woord. Porto in Portugal draagt nog het Latijnse woord voor haven. Diary komt van dies via het Latijnse diarium."),
    mk("Waarom zijn aquaducten zo bekend gebleven?", ["Er staan er nog veel, zoals de Pont du Gard.", "Ze werden pas in de middeleeuwen gebouwd.", "Ze bestaan alleen nog in verhalen.", "Ze werden alleen in Rome zelf gebouwd."], 0,
       "Overal in het rijk bouwden de Romeinen aquaducten. De Pont du Gard in Frankrijk en het aquaduct van Segovia in Spanje staan er nog."),
    mk("Welke vorm van exercitus is de accusatief?", ["exercitum", "exercitui", "exercitu", "exercituum"], 0,
       "Exercitus, exercitus, exercitui, exercitum, exercitu. Exercituum is genitief meervoud."),
    volgorde("Volg de weg van het water.",
             ["het water komt uit de bergen", "het stroomt door het aquaduct", "het komt in de stad", "het stroomt naar fonteinen en thermen"],
             "Ex montibus, per aquaeductum, in urbem, in fontes et thermas: de voorzetsels tonen de weg."),
    open_("Wat vind je het knapste aan de aquaducten of de wegen van de Romeinen? Leg uit.",
          "Bijvoorbeeld: dat een aquaduct over vele kilometers net genoeg helt om water te laten stromen, zonder pompen. Of dat de wegen zo stevig gebouwd waren dat sommige er na tweeduizend jaar nog liggen.",
          "Er is geen enkel juist antwoord. Gebruik iets uit de tekst of de uitleg."),
]
