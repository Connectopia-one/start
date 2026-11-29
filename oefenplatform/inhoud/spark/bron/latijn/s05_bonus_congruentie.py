# -*- coding: utf-8 -*-
from _b import *

TITEL = "Bijvoeglijke naamwoorden en congruentie (bonus): slaven en vrije mensen"
BRON = EIGEN + " Over slaven en vrijgelatenen in Rome: K. Bradley, Slavery and Society at Rome (Cambridge, 1994)."
INLEIDING = ("Waar gaat het over? Je leert het bijvoeglijk naamwoord bonus, bona, bonum (goed) en hoe het zich aanpast aan zijn zelfstandig naamwoord. "
             "Het tekstje gaat over Syrus, een slaaf uit Griekenland, die na vele jaren vrij wordt.")
UITLEG = ("Een bijvoeglijk naamwoord heeft drie geslachten: bonus (mannelijk) gaat zoals avus, bona (vrouwelijk) zoals rosa, bonum (onzijdig) zoals donum.\n\n"
          "Congruentie: het bijvoeglijk naamwoord neemt hetzelfde geslacht, getal en dezelfde naamval aan als het woord waarbij het hoort. "
          "Servum bonum: accusatief enkelvoud mannelijk. Ancillae bonae: nominatief meervoud vrouwelijk.\n\n"
          "Let op: de uitgang is niet altijd gelijk. Nauta (de zeeman) gaat zoals rosa, maar is mannelijk: nauta bonus.\n\n"
          "Een bijvoeglijk naamwoord kan ook naamwoordelijk gezegde zijn, met esse (zijn): Servus doctus est = de slaaf is geleerd. "
          "Ook dan congrueert het met het onderwerp: Servi miseri sunt.")
TEKST = ("In foro est mercatus servorum. Ibi stant multi servi et ancillae. Servi miseri sunt. "
         "Mercator servum Graecum laudat: 'Servus meus doctus et bonus est!' Dominus Lucius servum doctum emit. "
         "Nunc Syrus in villa Lucii habitat. Syrus filios domini docet. Lucius servum bonum amat. "
         "Post multos annos Lucius Syrum liberat. Nunc Syrus libertus est. Libertus pilleum portat. Syrus laetus est.")
WOORDEN = Wl(
    ("mercatus", "de markt, de verkoop"),
    ("stant", "staan"),
    ("ancillae", "de slavinnen, de dienstmeisjes"),
    ("miseri", "ongelukkig, ellendig"),
    ("Graecum", "Grieks"),
    ("meus", "mijn"),
    ("doctus", "geleerd, knap"),
    ("emit", "koopt"),
    ("Nunc", "nu"),
    ("docet", "onderwijst, geeft les aan"),
    ("Post", "na"),
    ("annos", "van annus, het jaar"),
    ("liberat", "maakt vrij, laat vrij"),
    ("libertus", "de vrijgelatene"),
    ("pilleum", "van pilleus, het vilten mutsje van een vrijgelatene"),
)
VRAGEN = [
    mk("Welk model volgt bona?", ["rosa", "avus", "donum", "geen van deze"], 0,
       "Bonus gaat zoals avus, bona zoals rosa en bonum zoals donum."),
    tabel("Is dit een juiste congruentie?",
          [("servum bonum", J), ("ancillae bonae", J), ("dona bona", J), ("servos bonas", F), ("rosam bonum", F), ("avi bona", F)],
          "Servos is mannelijk: servos bonos. Rosam is vrouwelijk: rosam bonam. Avi is mannelijk nominatief meervoud: avi boni."),
    keuze("Congruentie betekent dat het bijvoeglijk naamwoord hetzelfde [[*geslacht|woord|werkwoord]], getal en dezelfde [[*naamval|uitspraak|klemtoon]] heeft als het woord waarbij het hoort.",
          "Geslacht, getal en naamval moeten gelijk zijn. De uitgang hoeft niet altijd gelijk te zijn."),
    mk("Welke vorm past: de zeeman is goed, nauta ... est?", ["bonus", "bona", "bonum", "boni"], 0,
       "Nauta gaat zoals rosa, maar een zeeman is mannelijk. Dus nauta bonus."),
    mk("Wat is doctus in Servus doctus est?", ["naamwoordelijk gezegde", "lijdend voorwerp", "meewerkend voorwerp", "aanspreking"], 0,
       "Met esse vormt een bijvoeglijk naamwoord het naamwoordelijk gezegde: de slaaf is geleerd. Het staat in de nominatief, net als het onderwerp."),
    mk("Waarom staat er miseri en niet miser in Servi miseri sunt?", ["Het onderwerp is meervoud.", "Miseri is een lijdend voorwerp.", "Miseri hoort bij het werkwoord.", "Het is een genitief bij servi."], 0,
       "Het naamwoordelijk gezegde congrueert met het onderwerp: servi is nominatief meervoud, dus miseri ook."),
    sleep("Vul in: Lucius servum [[bonum]] amat. Ancillae [[miserae]] sunt.",
          ["bonus", "miseri"],
          "Servum is accusatief enkelvoud mannelijk, dus bonum. Ancillae is nominatief meervoud vrouwelijk, dus miserae."),
    mk("Waar worden de slaven verkocht?", ["op een markt op het forum", "in de villa van Lucius", "in een herberg langs de weg", "in een tempel bij de haven"], 0,
       "In foro est mercatus servorum: op het forum is een slavenmarkt."),
    mk("Waarom koopt Lucius Syrus?", ["De koopman zegt dat hij geleerd en goed is.", "Syrus is de sterkste van alle slaven op de markt.", "Syrus is een oude vriend van de familie van Lucius.", "Syrus is de goedkoopste slaaf van de hele markt."], 0,
       "Servus meus doctus et bonus est: zo prijst de koopman hem aan. Lucius koopt servum doctum."),
    tabel("Klopt dit volgens de tekst?",
          [("Syrus komt uit Griekenland.", J), ("Syrus geeft les aan de zonen van zijn heer.", J), ("Na vele jaren laat Lucius Syrus vrij.", J),
           ("Syrus blijft voor altijd slaaf.", F), ("Lucius verkoopt Syrus.", F), ("Syrus is op het einde verdrietig.", F)],
          "Lucius Syrum liberat: hij laat hem vrij. Syrus laetus est: hij is blij."),
    mk("Wat is een libertus?", ["een vrijgelaten slaaf", "een vrij geboren Romein", "een slaaf die gevlucht is", "een koopman die slaven verkoopt"], 0,
       "Een libertus was een slaaf die door zijn heer was vrijgelaten. Het woord liberare (vrijlaten) zit erin."),
    mk("Wat droeg een vrijgelatene volgens de tekst als teken?", ["een vilten mutsje", "een gouden ring", "een witte toga", "een ijzeren armband"], 0,
       "Libertus pilleum portat: de pilleus was een vilten muts. Hij was een teken van vrijheid."),
    mk("Waarom waren Griekse slaven vaak leraars in Rome?", ["Veel Grieken waren geleerd en spraken Grieks.", "Romeinen mochten zelf geen les geven aan kinderen.", "Grieken waren goedkoper dan alle andere slaven.", "Grieken kenden als enigen het Latijnse alfabet."], 0,
       "Rijke Romeinen wilden dat hun kinderen ook Grieks leerden, de taal van de wetenschap en de literatuur. Geleerde Griekse slaven gaven die les."),
    sorteer("Hoort het bijvoeglijk naamwoord bij servus, bij ancilla of bij donum?", ["servus", "ancilla", "donum"],
            [["bonus", "servus"], ["bona", "ancilla"], ["bonum", "donum"], ["doctum (lijdend voorwerp)", "servus"], ["misera", "ancilla"], ["magnum", "donum"]],
            "Mannelijk -us, vrouwelijk -a, onzijdig -um. Doctum kan ook bij donum horen, maar alleen servus kan doctus zijn: een geschenk is niet geleerd."),
    mk("Welke vorm van bonus past in: Mercator ancillas ... laudat?", ["bonas", "bonos", "bonae", "bona"], 0,
       "Ancillas is accusatief meervoud vrouwelijk, dus bonas."),
    mk("Hoe vertaal je Lucius servum bonum amat?", ["Lucius houdt van de goede slaaf.", "De goede slaaf houdt van Lucius.", "Lucius is een goede slaaf.", "Lucius koopt een goede slaaf."], 0,
       "Lucius is onderwerp, servum bonum lijdend voorwerp: bonum congrueert met servum."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["liberare", "liberaal"], ["doctus", "doctor"], ["miser", "miserie"], ["annus", "annuïteit (een jaarlijkse betaling)"]],
           ["bonus"],
           "Bonus staat er als extra: dat woord gebruik je in het Nederlands gewoon zoals het is. Let op: annuleren komt niet van annus, maar van nullus (geen)."),
    mk("Welke vorm is GEEN juiste vorm van bonus, bona, bonum?", ["bonis als nominatief", "bonarum als genitief", "bonorum als genitief", "bono als datief"], 0,
       "Bonis bestaat, maar als datief of ablatief meervoud. Bonarum en bonorum zijn genitief meervoud, bono is datief of ablatief."),
    mk("Hoe zeg je: de slaven zijn blij?", ["Servi laeti sunt.", "Servi laetus est.", "Servos laetos sunt.", "Servus laeti sunt."], 0,
       "Onderwerp in de nominatief meervoud servi, gezegde laeti dat congrueert, en sunt omdat het meervoud is."),
    open_("Hoe leefden slaven in Rome? Wat leert de tekst je, en wat vind jij ervan?",
          "Slaven werden op een markt verkocht en waren eigendom van hun heer. Sommigen deden zwaar werk, anderen waren geleerd en gaven les. Een heer kon een slaaf vrijlaten; dan werd hij libertus. Ik vind het onrechtvaardig dat mensen eigendom van anderen konden zijn.",
          "Er is geen enkel juist antwoord. Gebruik minstens twee feiten uit de tekst."),
]
