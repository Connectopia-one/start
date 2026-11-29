# -*- coding: utf-8 -*-
from _b import *

TITEL = "Lectuur: huwelijk, overspel en echtscheiding in Rome"
BRON = ("Eigen tekst van Connectopia, op basis van de Latijnse teksten in deze cursus (Corpus Iuris Civilis, Catullus, Tacitus, Cicero Pro Caelio, Piccolomini) en algemene naslagwerken over het Romeinse familierecht, zoals S. Treggiari, Roman Marriage (Oxford 1991). "
        "Er werd niets uit die boeken overgenomen.")
INLEIDING = ("Waar gaat het over? Dit hoofdstuk heeft geen Latijnse tekst. Je leest een Nederlandse tekst die de achtergrond geeft bij het thema Verboden liefde: hoe trouwden de Romeinen, wat was overspel, en hoe ging een scheiding? "
             "Lees de tekst goed, tik op een onderstreept woord voor de betekenis.")
TEKST = """Een huwelijk zonder priester

Voor een Romein was een huwelijk (matrimonium) geen religieuze plechtigheid, maar een afspraak tussen twee families. Het woord komt van mater: het huwelijk diende om kinderen te krijgen die wettige burgers waren. Het Corpus Iuris Civilis zegt het kort: een geldig huwelijk (iustae nuptiae) sluiten Romeinse burgers die huwbaar zijn en, als ze onder vaderlijk gezag staan, de toestemming van hun vader hebben. Een priester of een ambtenaar was niet nodig. Wat telde, was de wil om samen te leven als man en vrouw, de affectio maritalis.

Meisjes trouwden jong, vaak tussen hun twaalfde en twintigste, met een man die soms veel ouder was. De vader van de bruid gaf een bruidsschat (dos) mee. Die bleef in zekere zin van de vrouw: bij een scheiding moest de man ze meestal teruggeven. Zo had een rijke vrouw toch wat zekerheid.

Onder de hand van de man, of niet

In de vroege republiek kwam de vrouw bij het huwelijk vaak onder de macht (manus) van haar man: ze ging over naar zijn familie. Later werd het huwelijk zonder manus de regel. De vrouw bleef dan juridisch bij de familie van haar vader en behield haar eigen bezit. Dat verklaart waarom vrouwen als Clodia of Marcia rijk en zelfstandig konden zijn.

Scheiden was gemakkelijk

Omdat het huwelijk rustte op de wil van beide partners, kon het ook gemakkelijk eindigen. Een scheiding (divortium) kon door de man of de vrouw gevraagd worden, soms met één boodschap: res tuas tibi habeto, houd je spullen. In de voorname families werd er veel gescheiden en hertrouwd, vaak om politieke redenen. Sulla, Pompeius en Caesar trouwden elk meer dan eens. Cicero scheidde na dertig jaar van Terentia.

Overspel en de lex Iulia

Overspel (adulterium) was lang een zaak van de familie zelf. Keizer Augustus maakte er een misdaad van met de lex Iulia de adulteriis (18 voor Christus). Een man die zijn vrouw betrapte, moest van haar scheiden en haar aanklagen; deed hij dat niet, dan kon hij zelf gestraft worden als koppelaar. Een vrouw kon haar man niet op dezelfde manier aanklagen. De wet trof ook ontucht (stuprum) met een ongehuwde vrije vrouw of een weduwe. Augustus wilde zo de oude zeden (mos maiorum) herstellen en meer wettige kinderen. Ironisch genoeg moest hij zijn eigen dochter Julia en later zijn kleindochter verbannen wegens overspel.

Liefde in de literatuur

Een liefdesrelatie buiten het huwelijk was dus riskant. Toch, of juist daarom, schreven dichters er graag over. Catullus bezingt Lesbia, een getrouwde vrouw. Bij Tacitus is Nero's liefde voor Poppaea, de vrouw van Otho, een stap naar de moord op zijn moeder. In de renaissance maakte Piccolomini van overspel een spannend verhaal. Romeinse liefdespoëzie zegt daarom vaak meer over verlangen en vrijheid dan over het gewone huwelijksleven."""
WOORDEN = Wl(
    ("matrimonium", "het huwelijk"),
    ("affectio", "affectio maritalis: de wil om als man en vrouw samen te leven"),
    ("dos", "de bruidsschat"),
    ("manus", "letterlijk de hand: de macht van de man over zijn vrouw"),
    ("divortium", "de echtscheiding"),
    ("adulterium", "het overspel"),
    ("stuprum", "de ontucht"),
    ("mos", "mos maiorum: de zeden van de voorouders"),
)

VRAGEN = [
    mk("Wat was nodig voor een geldig Romeins huwelijk?",
       ["de wil om samen te leven", "een priester", "een ambtenaar van de stad", "een feest in de tempel"], 0,
       "De affectio maritalis, de wil om als man en vrouw samen te leven, was de kern. Bovendien moesten beiden burger en huwbaar zijn, en was de toestemming van de vader nodig."),
    tabel("Klopt dit over het Romeinse huwelijk?",
          [("Het was in de eerste plaats een afspraak tussen families.", J),
           ("Meisjes trouwden vaak jong.", J),
           ("Een priester moest het huwelijk inzegenen.", F),
           ("Het doel was vooral wettige kinderen krijgen.", J),
           ("De bruid koos altijd zelf haar man.", F)],
          "Het woord matrimonium komt van mater. Huwelijken werden vaak door de vaders geregeld, zoals Lucretia bij Piccolomini klaagt."),
    mk("Wat is de dos?",
       ["de bruidsschat", "de trouwring", "de bruidsjurk", "het huwelijksfeest"], 0,
       "De vader van de bruid gaf die mee. Bij een scheiding moest de man ze meestal teruggeven."),
    mk("Waarom was de bruidsschat belangrijk voor de vrouw?",
       ["die gaf haar zekerheid", "ze kon er een huis mee kopen", "ze moest die aan de staat geven", "ze kreeg die van haar man"], 0,
       "Omdat de man de bruidsschat bij een scheiding moest teruggeven, stond een rijke vrouw niet met lege handen."),
    tabel("Wat is het verschil tussen een huwelijk met en zonder manus?",
          [("Met manus ging de vrouw over naar de familie van haar man.", J),
           ("Zonder manus bleef ze juridisch bij de familie van haar vader.", J),
           ("Zonder manus verloor ze al haar bezit aan haar man.", F),
           ("In de keizertijd was het huwelijk met manus de regel.", F)],
          "Later werd het huwelijk zonder manus de regel. Daardoor konden vrouwen zelfstandiger en rijker zijn."),
    mk("Hoe kon een Romeins huwelijk eindigen?",
       ["met een eenvoudige verklaring", "enkel door de dood", "enkel met toestemming van de keizer", "enkel na een proces van jaren"], 0,
       "Res tuas tibi habeto: houd je spullen. Omdat het huwelijk rustte op de wil van beide partners, kon het ook eindigen als die wil verdween."),
    keuze("Res tuas tibi habeto: habeto is een [[*imperativus futurum|indicativus futurum|infinitivus]]. Tuas hoort bij [[*res|tibi|habeto]].",
          "Houd je spullen voor jezelf. Een formule bij het verbreken van een huwelijk."),
    tabel("Wie scheidde volgens de tekst?",
          [("Cicero, van Terentia.", J),
           ("Caesar trouwde meer dan eens.", J),
           ("Pompeius bleef zijn hele leven ongehuwd.", F),
           ("Augustus scheidde nooit en trouwde maar één keer.", F)],
          "In de voorname families werd vaak gescheiden en hertrouwd, ook om politieke verbonden te sluiten. Augustus zelf trouwde trouwens drie keer."),
    mk("Wat deed de lex Iulia de adulteriis?",
       ["ze maakte van overspel een misdaad", "ze verbood scheiden", "ze verbood trouwen onder de twintig", "ze gaf vrouwen stemrecht"], 0,
       "Augustus maakte in 18 voor Christus van overspel een zaak voor de rechter. Vroeger regelde de familie het zelf."),
    tabel("Klopt dit over de lex Iulia?",
          [("Een man die zijn vrouw betrapte, moest van haar scheiden.", J),
           ("Een man die zijn overspelige vrouw hield, kon zelf gestraft worden.", J),
           ("Een vrouw kon haar man op dezelfde manier aanklagen.", F),
           ("Ook ontucht met een ongehuwde vrije vrouw werd gestraft.", J),
           ("De wet gold enkel voor slaven.", F)],
          "Dat sluit aan bij Codex 9.9.11 en 9.9.1 in het Corpus Iuris: wie zijn vrouw hield, kon haar niet aanklagen, en vrouwen kregen dat recht niet."),
    mk("Waarom maakte Augustus deze wet?",
       ["om de oude zeden te herstellen", "om meer belastingen te innen", "om Julia te beschermen", "om de senaat te verzwakken"], 0,
       "Hij wilde de mos maiorum, de zeden van de voorouders, en meer wettige kinderen in de hogere klassen."),
    mk("Wat is ironisch aan de wet van Augustus?",
       ["zijn dochter werd verbannen", "hij werd zelf veroordeeld", "de wet werd meteen afgeschaft", "niemand in Rome volgde de wet"], 0,
       "Zijn dochter Julia en later zijn kleindochter werden verbannen wegens overspel. De keizer kon zijn eigen familie niet aan zijn regels houden."),
    koppel("Koppel het Latijnse woord aan de betekenis.",
           [["divortium", "echtscheiding"], ["adulterium", "overspel"], ["stuprum", "ontucht"], ["matrimonium", "huwelijk"]],
           ["bruiloftsfeest"],
           "Divortium komt van divertere, uit elkaar gaan. Adulterium is verwant met alter, de ander."),
    tabel("Welke teksten uit deze cursus gaan over een verboden liefde?",
          [("Catullus over Lesbia.", J),
           ("Tacitus over Nero en Poppaea.", J),
           ("Vesalius over het heiligbeen.", F),
           ("Ausonius over Burdigala.", F)],
          "Telkens gaat het om een getrouwde vrouw en een andere man: overspel, wat de lex Iulia net wilde bestraffen."),
    mk("Van welk Latijns woord komt het woord matrimonium?",
       ["mater", "maritus", "matrona", "mos"], 0,
       "Het huwelijk maakte een vrouw tot mater, moeder van wettige kinderen. Ook patrimonium (erfgoed) komt van pater."),
    mk("Waarom konden vrouwen als Clodia rijk en zelfstandig zijn?",
       ["huwelijk zonder manus", "ze waren priesteressen", "ze waren keizerinnen", "ze waren slavinnen"], 0,
       "Zonder manus bleef hun bezit van hen, en na de dood van hun vader beheerden ze het vaak zelf, met een voogd die weinig te zeggen had."),
    keuze("In de keizertijd was het huwelijk [[*zonder manus|met manus|enkel voor slaven]] de regel. Een vrouw bleef dan bij de familie van haar [[*vader|man|zoon]].",
          "Daarom heet een getrouwde vrouw nog altijd naar de familienaam van haar vader: Clodia uit de gens Claudia, Terentia uit de gens Terentia."),
    mk("Waarom schreven dichters graag over verboden liefde?",
       ["om verlangen en vrijheid", "omdat het verplicht was", "omdat de keizer het vroeg", "omdat er niets anders was"], 0,
       "Liefdespoëzie zet het persoonlijke gevoel tegenover de plicht en de regels van de maatschappij. Dat maakt ze spannend."),
    sleep("Vul aan: een scheiding heet in het Latijn [[divortium]], een bruidsschat heet [[dos]].",
          ["adulterium", "manus"],
          "Divortium en dos zijn begrippen uit het Romeinse familierecht."),
    open_("Vergelijk het Romeinse huwelijk met een huwelijk vandaag in België. Noem twee overeenkomsten of verschillen.",
          "Verschillen: in Rome was geen ambtenaar of priester nodig, de vader moest toestemming geven en meisjes trouwden heel jong; vandaag trouw je voor de ambtenaar van de burgerlijke stand, vanaf achttien jaar en zonder toestemming van je ouders. In Rome had een man meer rechten dan een vrouw bij overspel; vandaag zijn ze gelijk voor de wet. Overeenkomst: in beide gevallen kan een huwelijk ontbonden worden door een scheiding, en gaat het om de vrije wil van de partners.",
          "Elk goed onderbouwd antwoord is goed."),
]
