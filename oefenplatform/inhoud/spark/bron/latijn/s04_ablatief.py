# -*- coding: utf-8 -*-
from _b import *

TITEL = "De ablatief: middel, plaats, tijd en scheiding, op reis"
BRON = EIGEN + " Over de Via Appia: aangelegd vanaf 312 voor Christus door Appius Claudius, van Rome naar het zuiden van Italië."
INLEIDING = ("Waar gaat het over? Je leert de laatste naamval van de modellen rosa, avus en donum: de ablatief. "
             "Die zegt waarmee, waar, wanneer of waarvandaan iets gebeurt. In het tekstje gaat Gaius op reis over de Via Appia, de beroemdste weg van Rome.")
UITLEG = ("De ablatief: rosa wordt rosā (meervoud rosis), avus wordt avo (meervoud avis), donum wordt dono (meervoud donis).\n\n"
          "Zonder voorzetsel kan de ablatief zeggen:\n"
          "waarmee (middel): carro portat = hij vervoert met een kar.\n"
          "wanneer (tijd): prima hora = in het eerste uur.\n\n"
          "Met een voorzetsel:\n"
          "in + ablatief: waar? in oppido = in de stad.\n"
          "ex of e, a of ab, de + ablatief: waarvandaan? ex villa = uit het huis.\n"
          "cum + ablatief: met wie? cum servo = met de slaaf.\n\n"
          "Let op het verschil: in + accusatief betekent waarheen? in oppidum = naar de stad. Ook ad + accusatief betekent naar: ad oppidum.")
TEKST = ("Prima luce Gaius cum servo ex villa ambulat. Gaius ad oppidum Capuam properat. Via longa est. "
         "Multas horas in via Appia ambulant. In via multi carri et equi sunt. Mercator saccos carro portat. "
         "Meridie Gaius et servus in umbra sedent. Ex rivo aquam bibunt. Vespera in oppidum veniunt. "
         "In oppido taberna est. Ibi Gaius cum amicis cenat et fabulas narrat.")
WOORDEN = Wl(
    ("Prima luce", "bij het eerste licht, bij zonsopgang"),
    ("ambulat", "wandelt, vertrekt te voet"),
    ("oppidum", "de stad"),
    ("Capuam", "Capua, een stad ten zuiden van Rome"),
    ("properat", "haast zich"),
    ("longa", "lang"),
    ("horas", "van hora, het uur"),
    ("carri", "de karren"),
    ("equi", "de paarden"),
    ("Mercator", "de koopman"),
    ("saccos", "van saccus, de zak"),
    ("carro", "met de kar"),
    ("Meridie", "'s middags"),
    ("umbra", "de schaduw"),
    ("sedent", "zitten"),
    ("rivo", "van rivus, de beek"),
    ("bibunt", "drinken"),
    ("Vespera", "'s avonds"),
    ("veniunt", "komen"),
    ("taberna", "de herberg, de winkel"),
    ("fabulas", "van fabula, het verhaal"),
    ("narrat", "vertelt"),
)
VRAGEN = [
    mk("Wat is de ablatief enkelvoud van rosa?", ["rosā", "rosam", "rosae", "rosis"], 0,
       "Rosā, met een lange a. In een gewone tekst zie je het streepje niet: dan lijkt het op de nominatief rosa."),
    tabel("Klopt deze ablatief?",
          [("avo is ablatief enkelvoud van avus.", J), ("donis is ablatief meervoud van donum.", J), ("rosis is ablatief meervoud van rosa.", J),
           ("avum is ablatief enkelvoud van avus.", F), ("dona is ablatief meervoud van donum.", F), ("rosas is ablatief meervoud van rosa.", F)],
          "Avum, dona en rosas zijn accusatieven. Let op: avo en rosis zijn ook datief. De zin beslist."),
    mk("Wat zegt de ablatief in carro portat?", ["waarmee: met een kar", "waar: in een kar", "wanneer: tijdens de kar", "waarvandaan: uit een kar"], 0,
       "Een ablatief zonder voorzetsel kan het middel geven: hij vervoert de zakken met een kar."),
    mk("Wat zegt prima luce?", ["wanneer: bij zonsopgang", "waarmee: met het eerste licht", "waar: in het licht", "met wie: met Lux"], 0,
       "Een ablatief zonder voorzetsel kan ook een tijd geven: bij het eerste licht."),
    sorteer("Welke rol heeft de ablatief?", ["middel (waarmee?)", "plaats (waar?)", "tijd (wanneer?)", "scheiding (waarvandaan?)"],
            [["carro portat", "middel (waarmee?)"], ["in oppido", "plaats (waar?)"], ["meridie", "tijd (wanneer?)"],
             ["ex rivo", "scheiding (waarvandaan?)"], ["in umbra", "plaats (waar?)"], ["ex villa", "scheiding (waarvandaan?)"]],
            "Met in staat de ablatief voor een plaats, met ex voor waarvandaan. Zonder voorzetsel: middel of tijd."),
    keuze("In oppido betekent [[*in de stad|naar de stad|uit de stad]], in oppidum betekent [[*naar de stad|in de stad|met de stad]].",
          "In + ablatief: waar? In + accusatief: waarheen? Eén letter maakt het verschil."),
    mk("Welke vorm hoort bij: Gaius komt uit het huis?", ["ex villa", "in villam", "ad villam", "cum villa"], 0,
       "Ex + ablatief: waarvandaan. In villam en ad villam betekenen naar het huis."),
    mk("Hoe vertaal je cum servo?", ["met de slaaf", "aan de slaaf", "van de slaaf", "naar de slaaf"], 0,
       "Cum + ablatief: met wie? Gaius reist met zijn slaaf."),
    mk("Waar gaat Gaius naartoe?", ["naar Capua", "naar Rome", "naar zee", "naar zijn villa"], 0,
       "Gaius ad oppidum Capuam properat: hij haast zich naar de stad Capua. Ad + accusatief: naar."),
    tabel("Klopt dit volgens de tekst?",
          [("Gaius vertrekt bij zonsopgang.", J), ("Er zijn veel karren en paarden op de weg.", J), ("'s Middags zitten ze in de schaduw.", J),
           ("Gaius reist alleen.", F), ("De koopman draagt de zakken op zijn rug.", F), ("Ze komen 's morgens in de stad aan.", F)],
          "Gaius reist cum servo. De koopman vervoert ze met een kar (carro). Ze komen aan vespera, 's avonds."),
    mk("Wat doen Gaius en de slaaf bij de beek?", ["Ze drinken water uit de beek.", "Ze wassen hun voeten in de beek.", "Ze vangen vissen uit de beek.", "Ze steken de beek over met de kar."], 0,
       "Ex rivo aquam bibunt: ze drinken water uit de beek. Ex rivo is een ablatief met ex: waarvandaan."),
    mk("Wat doet Gaius in de herberg?", ["Hij eet en vertelt verhalen.", "Hij slaapt en rust een hele dag.", "Hij koopt een nieuw sterk paard.", "Hij verkoopt de zakken van de koopman."], 0,
       "Ibi Gaius cum amicis cenat et fabulas narrat: hij eet met vrienden en vertelt verhalen. Fabula geeft het Nederlandse fabel."),
    sleep("Vul in: Gaius [[in]] oppido cenat. Servus aquam [[ex]] rivo portat.",
          ["ad", "cum"],
          "In + ablatief voor de plaats waar hij eet. Ex + ablatief: hij haalt water uit de beek."),
    mk("Welke rol heeft de ablatief in Mercator saccos carro portat?", ["middel", "plaats", "tijd", "scheiding"], 0,
       "Carro zegt waarmee de koopman de zakken vervoert. Er staat geen voorzetsel bij."),
    mk("Welke vorm past: de slaaf wandelt NAAR de herberg?", ["ad tabernam", "in taberna", "ex taberna", "cum taberna"], 0,
       "Naar: ad + accusatief, of in + accusatief (in tabernam). In taberna is: in de herberg."),
    mk("Wat was de Via Appia?", ["een grote weg van Rome naar het zuiden", "een rivier tussen Rome en Capua", "een markt in het centrum van Rome", "een tempel voor de god van het reizen"], 0,
       "De Via Appia werd vanaf 312 voor Christus aangelegd door Appius Claudius. Ze liep van Rome naar het zuiden, later tot Brundisium."),
    tabel("Hoort dit voorzetsel bij de ablatief?",
          [("ex", J), ("cum", J), ("de", J), ("ad", F), ("in, als het naar betekent", F)],
          "Ex, a/ab, de en cum gaan met de ablatief. Ad gaat met de accusatief, en in ook als het een richting aangeeft."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["hora", "uur"], ["umbra", "ombre (Frans: schaduw)"], ["fabula", "fabel"], ["narrare", "narratief"]],
           ["oppas"],
           "Oppas is een Nederlands woord zonder Latijnse wortel. Uur komt van hora, via het Frans heure."),
    volgorde("Zet de reis van Gaius in de juiste volgorde.",
             ["Gaius vertrekt uit de villa", "hij wandelt urenlang op de Via Appia", "hij rust in de schaduw en drinkt uit de beek", "hij komt 's avonds aan in de stad", "hij eet met vrienden in de herberg"],
             "Let op de tijdsaanduidingen: prima luce, meridie, vespera. Ze staan allemaal in de ablatief van tijd."),
    open_("Romeinen reisden veel minder snel dan wij. Hoe reisden ze, en wat vind je terug in de tekst?",
          "Ze reisden te voet, te paard of met een kar over geplaveide wegen zoals de Via Appia. Onderweg rustten ze en sliepen ze in herbergen (tabernae). In de tekst wandelt Gaius de hele dag en eet hij 's avonds in een herberg.",
          "Denk aan te voet, paarden, karren en herbergen."),
]
