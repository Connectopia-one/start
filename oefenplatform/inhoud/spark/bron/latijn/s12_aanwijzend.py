# -*- coding: utf-8 -*-
from _b import *

TITEL = "Aanwijzende voornaamwoorden, signaalwoorden en verwijswoorden: Romulus en Remus"
BRON = EIGEN + " Het verhaal van Romulus en Remus staat onder meer bij Livius, Ab urbe condita I, 3-7."
INLEIDING = ("Waar gaat het over? Je leert de aanwijzende voornaamwoorden: is (hij, die), hic (deze), ille (die daar), iste (die van jou), idem (dezelfde) en ipse (zelf). "
             "Je leert ook hoe signaalwoorden en verwijswoorden je helpen om een tekst te begrijpen. Het tekstje vertelt de sage van Romulus en Remus, de stichters van Rome.")
UITLEG = ("is, ea, id (hij, zij, het; die): genitief eius (zijn, haar), datief ei, accusatief eum, eam, id. Meervoud ei, eae, ea; genitief eorum, earum (hun); accusatief eos, eas, ea.\n"
          "hic, haec, hoc: deze, dit (dichtbij). ille, illa, illud: die, dat (verder weg). iste, ista, istud: die daar (bij jou).\n"
          "idem, eadem, idem: dezelfde. ipse, ipsa, ipsum: zelf.\n\n"
          "Verwijswoorden verwijzen naar iets wat al gezegd is: is, hic, ille, maar ook ibi (daar) en tunc (toen). Zoek telkens naar wie of wat ze verwijzen.\n"
          "Signaalwoorden tonen hoe zinnen samenhangen: et (en), sed (maar), etiam (ook), deinde (daarna), primum (eerst), praeterea (bovendien), nam (want), itaque (daarom).\n\n"
          "Let op: eius en eorum vertaal je als zijn, haar, hun, maar van iemand anders dan het onderwerp. Voor het onderwerp zelf gebruik je suus.")
TEKST = ("Olim in Italia erant duo fratres, Romulus et Remus. Mater eorum erat Rhea Silvia. Rex Amulius pueros timebat. Itaque eos in cista ad Tiberim posuit. "
         "Sed lupa eos invenit et ipsa pueros aluit. Deinde pastor Faustulus eos in casam suam portavit. Ibi pueri cum eo habitabant. "
         "Postea fratres urbem novam aedificare volebant. Tunc fratres pugnabant, et Romulus Remum necavit. "
         "Is urbem novam aedificavit. Haec urbs est Roma: ea nomen Romuli habet. Idem Romulus primus rex Romae erat.")
WOORDEN = Wl(
    ("Olim", "eens, lang geleden"),
    ("duo", "twee"),
    ("timebat", "vreesde (timere)"),
    ("Itaque", "daarom"),
    ("cista", "de mand"),
    ("Tiberim", "de Tiber, de rivier van Rome"),
    ("lupa", "de wolvin"),
    ("invenit", "vond (invenire)"),
    ("aluit", "voedde (alere)"),
    ("pastor", "de herder"),
    ("casam", "van casa, de hut"),
    ("volebant", "wilden (velle)"),
    ("pugnabant", "vochten (pugnare)"),
    ("necavit", "doodde (necare)"),
    ("nomen", "de naam"),
    ("primus", "de eerste"),
)
VRAGEN = [
    mk("Naar wie verwijst eos in Itaque eos in cista ad Tiberim posuit?", ["naar Romulus en Remus", "naar Rhea Silvia", "naar koning Amulius", "naar de wolvin"], 0,
       "Eos is accusatief meervoud mannelijk: hen. In de zin ervoor gaat het over pueros, de jongens."),
    mk("Wat betekent mater eorum?", ["hun moeder", "zijn moeder", "de moeder zelf", "deze moeder"], 0,
       "Eorum is genitief meervoud van is: van hen, hun."),
    mk("Wat betekent ipsa in lupa ipsa pueros aluit?", ["zelf", "deze", "dezelfde", "die daar"], 0,
       "Ipse, ipsa, ipsum betekent zelf: de wolvin zelf voedde de jongens."),
    koppel("Koppel het voornaamwoord aan zijn betekenis.",
           [["hic", "deze (dichtbij)"], ["ille", "die (verder weg)"], ["idem", "dezelfde"], ["ipse", "zelf"], ["is", "hij, die"]],
           ["wie?"],
           "Wie? is een vragend voornaamwoord: quis. Dat staat niet bij de aanwijzende voornaamwoorden."),
    tabel("Klopt deze vorm?",
          [("haec is vrouwelijk van hic.", J), ("illud is onzijdig van ille.", J), ("eius is genitief van is.", J),
           ("eadem is mannelijk van idem.", F), ("eum is vrouwelijk accusatief van is.", F), ("ipsum is het meervoud van ipse.", F)],
          "Eadem is vrouwelijk, eum is mannelijk (vrouwelijk is eam) en ipsum is onzijdig enkelvoud."),
    sorteer("Is het een signaalwoord of een verwijswoord?", ["signaalwoord", "verwijswoord"],
            [["itaque", "signaalwoord"], ["eos", "verwijswoord"], ["deinde", "signaalwoord"], ["ibi", "verwijswoord"], ["sed", "signaalwoord"], ["tunc", "verwijswoord"]],
            "Signaalwoorden tonen het verband tussen zinnen (daarom, daarna, maar). Verwijswoorden staan voor iets wat al genoemd is (hen, daar, toen)."),
    mk("Welk verband toont itaque?", ["een gevolg: daarom", "een tegenstelling: maar", "een opsomming: en ook", "een tijd: daarna"], 0,
       "De koning vreesde de jongens, daarom zette hij hen in een mand. Itaque geeft het gevolg."),
    mk("Waar verwijst ibi naar in Ibi pueri cum eo habitabant?", ["naar de hut van Faustulus", "naar de rivier de Tiber", "naar de stad Rome", "naar het paleis van Amulius"], 0,
       "In de zin ervoor brengt Faustulus de jongens in casam suam, zijn hut. Ibi: daar, in die hut."),
    keuze("In Is urbem novam aedificavit verwijst is naar [[*Romulus|Remus|Faustulus]], en in ea nomen Romuli habet verwijst ea naar [[*de stad|de wolvin|de moeder]].",
          "Romulus doodde Remus; dus is is Romulus. Ea is vrouwelijk, zoals urbs: de stad draagt de naam van Romulus."),
    tabel("Klopt dit volgens de tekst?",
          [("Romulus en Remus waren broers.", J), ("Een wolvin voedde de jongens.", J), ("Een herder nam de jongens mee naar zijn hut.", J),
           ("Koning Amulius hield van de jongens.", F), ("Remus werd de eerste koning van Rome.", F), ("De stad kreeg de naam van Remus.", F)],
          "Amulius vreesde hen (timebat). Romulus doodde Remus en werd de eerste koning; de stad draagt zijn naam."),
    mk("Waarom zette Amulius de jongens bij de rivier?", ["Hij vreesde hen.", "Hij wilde hen redden.", "Hun moeder vroeg het.", "De goden bevalen het."], 0,
       "Rex Amulius pueros timebat. Itaque ...: hij was bang dat ze later koning zouden worden."),
    mk("Wat betekent Idem Romulus primus rex Romae erat?", ["Diezelfde Romulus was de eerste koning van Rome.", "Romulus zelf was de koning van de eerste stad.", "Ook Remus was de eerste koning van Rome.", "Deze Romulus was een koning van Rome."], 0,
       "Idem betekent dezelfde: dezelfde Romulus die de stad stichtte, werd ook de eerste koning."),
    sleep("Vul in: Faustulus [[eos]] in casam portavit. Pueri cum [[eo]] habitabant.",
          ["eas", "eum"],
          "Eos: hen (de jongens, mannelijk meervoud). Cum + ablatief: cum eo, met hem."),
    mk("Welk signaalwoord betekent maar?", ["sed", "et", "deinde", "nam"], 0,
       "Sed geeft een tegenstelling: de koning wilde de jongens kwijt, maar een wolvin vond hen."),
    volgorde("Zet het verhaal in de juiste volgorde.",
             ["Amulius zet de jongens bij de Tiber", "een wolvin vindt en voedt hen", "de herder Faustulus neemt hen mee", "de broers willen een stad bouwen", "Romulus doodt Remus en sticht Rome"],
             "De signaalwoorden sed, deinde, postea en tunc helpen je de volgorde te volgen."),
    mk("Wat is een sage, zoals het verhaal van Romulus en Remus?", ["een oud verhaal dat deels verzonnen is", "een verslag van een historicus met bewijzen", "een wet uit de tijd van de koningen", "een gedicht om de goden te eren"], 0,
       "Een sage vertelt over een echt bestaande plaats, zoals Rome, maar de gebeurtenissen zijn grotendeels verzonnen. De Romeinen vertelden ze om hun afkomst te verklaren."),
    mk("Welke vorm van hic past: ... urbs (deze stad)?", ["haec", "hic", "hoc", "hanc"], 0,
       "Urbs is vrouwelijk, nominatief: haec urbs. Hanc is de accusatief."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["pastor", "pastoor"], ["nomen", "nominatief"], ["primus", "primeur"], ["idem", "identiek"]],
           ["wolf"],
           "Wolf is een Germaans woord. Een pastoor is letterlijk een herder van zijn gelovigen."),
    mk("Hoe kan je in een moeilijke tekst het snelst ontdekken waarover hij gaat?", ["Lees de titel, de inleiding en kijk naar namen.", "Zoek meteen elk woord op in het woordenboek.", "Begin met de laatste zin en lees terug.", "Lees alleen de werkwoorden van elke zin."], 0,
       "Voor je begint te lezen, maak je een verwachting met de titel, de inleiding, prenten en de namen in de tekst."),
    open_("Waarom vonden de Romeinen het verhaal van Romulus en Remus zo belangrijk?",
          "Het verklaarde hoe Rome ontstaan was en waarom de stad Roma heette. Het toonde dat de goden Rome beschermden, want een wolvin redde de stichters. De wolvin met de tweeling werd een symbool van de stad.",
          "Denk aan de naam van de stad en aan de wolvin."),
]
