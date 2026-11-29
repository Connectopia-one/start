# -*- coding: utf-8 -*-
from _b import *

TITEL = "Genitief, datief en aanspreking: het Romeinse huis"
BRON = EIGEN + " Over het Romeinse huis: zie ook de opgravingen van Pompeii (Parco Archeologico di Pompei)."
INLEIDING = ("Waar gaat het over? Je leert drie nieuwe naamvallen. De genitief zegt van wie iets is, de datief zegt aan wie iets gegeven wordt, en de vocatief gebruik je om iemand aan te spreken. "
             "Het tekstje speelt in een Romeins huis met een atrium, de grote hal met een opening in het dak.")
UITLEG = ("Genitief: van wie? Villa domini = het huis van de heer. Vaak vertaal je met van.\n"
          "Datief: aan wie, voor wie? Servus domino vinum dat = de slaaf geeft wijn aan de heer. Dat heet het meewerkend voorwerp.\n"
          "Vocatief: de aanspreking. Dave, veni! = Davus, kom!\n\n"
          "rosa: genitief rosae (meervoud rosarum), datief rosae (meervoud rosis), vocatief rosa (meervoud rosae).\n"
          "avus: genitief avi (meervoud avorum), datief avo (meervoud avis), vocatief ave (meervoud avi).\n"
          "donum: genitief doni (meervoud donorum), datief dono (meervoud donis).\n\n"
          "Let op: rosae kan vier dingen zijn: genitief of datief enkelvoud, of nominatief of vocatief meervoud. Kijk naar de rest van de zin. "
          "Bij woorden op -us eindigt de vocatief op -e: Marce, Dave. Woorden op -ius krijgen -i: Tullius wordt Tulli.")
TEKST = ("Ecce villa Marci. Marcus est dominus villae. Atrium villae magnum est. In atrio est impluvium. In impluvio est aqua pluviae. "
         "Prope atrium est triclinium. Ibi dominus et amici cenant. Dominus servum vocat: 'Dave, veni!' Davus domino vinum dat. "
         "Amici domini vinum laudant. Filia domini, Tullia, columbis cibum dat. 'Tullia,' inquit mater, 'columbae tuae laetae sunt!'")
WOORDEN = Wl(
    ("Ecce", "kijk, zie hier"),
    ("dominus", "de heer, de meester van het huis"),
    ("Atrium", "de grote hal vooraan in een Romeins huis"),
    ("In atrio", "in het atrium"),
    ("impluvium", "het waterbekken in het atrium, onder de opening in het dak"),
    ("pluviae", "van pluvia, de regen"),
    ("Prope", "dichtbij"),
    ("triclinium", "de eetkamer, met drie ligbedden"),
    ("amici", "de vrienden"),
    ("cenant", "eten (het avondmaal)"),
    ("vocat", "roept"),
    ("veni", "kom!"),
    ("vinum", "de wijn"),
    ("cibum", "van cibus, het voedsel"),
    ("inquit", "zegt (tussen een citaat)"),
    ("mater", "de moeder"),
    ("tuae", "jouw"),
)
VRAGEN = [
    koppel("Koppel de naamval aan de vraag die erbij hoort.",
           [["nominatief", "wie of wat doet iets?"], ["accusatief", "wie of wat ondergaat het?"], ["genitief", "van wie?"], ["datief", "aan of voor wie?"], ["vocatief", "wie spreek je aan?"]],
           ["waar en wanneer?"],
           "Waar en wanneer hoort niet bij deze naamvallen. Dat komt vaak met de ablatief, in het volgende hoofdstuk."),
    mk("Wat betekent villa Marci?", ["het huis van Marcus", "Marcus in het huis", "het huis aan Marcus", "Marcus, het huis!"], 0,
       "Marci is genitief van Marcus: van Marcus."),
    mk("Wat is domino in Davus domino vinum dat?", ["datief: aan de heer", "genitief: van de heer", "nominatief: de heer", "vocatief: heer!"], 0,
       "Domino is datief enkelvoud: Davus geeft wijn aan de heer. Domino is het meewerkend voorwerp."),
    mk("Hoe spreek je Davus aan?", ["Dave", "Davi", "Davum", "Davo"], 0,
       "Woorden op -us krijgen in de vocatief -e: Dave, veni! Davus, kom!"),
    tabel("Klopt deze vorm?",
          [("Rosarum is genitief meervoud van rosa.", J), ("Avis is datief meervoud van avus.", J), ("Doni is genitief enkelvoud van donum.", J),
           ("Avo is genitief enkelvoud van avus.", F), ("Rosis is accusatief meervoud van rosa.", F), ("Marce is genitief van Marcus.", F)],
          "Avo is datief, de genitief is avi. Rosis is datief meervoud, de accusatief meervoud is rosas. Marce is vocatief."),
    sorteer("Genitief, datief of vocatief?", ["genitief", "datief", "vocatief"],
            [["villae (het atrium van de villa)", "genitief"], ["domino (hij geeft aan de heer)", "datief"], ["Dave!", "vocatief"],
             ["columbis (ze geeft voedsel aan de duiven)", "datief"], ["domini (de vrienden van de heer)", "genitief"], ["Tullia! (zegt de moeder)", "vocatief"]],
            "Kijk telkens naar de rest van de zin: wie bezit iets, wie krijgt iets, of wie wordt aangesproken?"),
    keuze("In Atrium villae magnum est is villae [[*genitief enkelvoud|nominatief meervoud|datief enkelvoud]], want het betekent [[*van het huis|de huizen|aan het huis]].",
          "Atrium villae: het atrium van het huis. Rosae en villae kunnen ook nominatief meervoud zijn, maar dat past hier niet."),
    mk("Wat is het impluvium?", ["een waterbekken in het atrium", "een tuin achter het huis", "een eetkamer met drie bedden", "een kapelletje voor de huisgoden"], 0,
       "In impluvio est aqua pluviae: in het impluvium staat regenwater. Het viel door de opening in het dak, het compluvium."),
    mk("Waar eten de heer en zijn vrienden?", ["in het triclinium", "in het atrium bij de deur", "in de tuin achter het huis", "in de keuken bij de slaven"], 0,
       "Ibi dominus et amici cenant: daar, in het triclinium. Romeinen aten liggend op drie ligbedden, vandaar tri-."),
    tabel("Klopt dit volgens de tekst?",
          [("Marcus is de heer van het huis.", J), ("De vrienden prijzen de wijn.", J), ("Tullia geeft voedsel aan de duiven.", J),
           ("Davus is de zoon van Marcus.", F), ("Het atrium is klein.", F), ("De moeder roept Davus.", F)],
          "Davus is een slaaf (servus). Atrium magnum est: het atrium is groot. De heer roept Davus; de moeder spreekt Tullia aan."),
    mk("Hoe vertaal je Amici domini vinum laudant?", ["De vrienden van de heer prijzen de wijn.", "De vrienden prijzen de wijn aan de heer.", "De heer prijst de wijn van zijn vrienden.", "Vrienden, prijs de wijn van de heer!"], 0,
       "Amici is het onderwerp (nominatief meervoud), domini genitief bij amici, vinum lijdend voorwerp."),
    mk("Wat is columbis in Tullia columbis cibum dat?", ["datief meervoud", "genitief meervoud", "accusatief meervoud", "nominatief meervoud"], 0,
       "Columbis is datief meervoud: aan de duiven. Cibum is het lijdend voorwerp: wat geeft ze?"),
    mk("Welke vorm van rosa is GEEN mogelijkheid voor rosae?", ["accusatief meervoud", "genitief enkelvoud", "datief enkelvoud", "nominatief meervoud"], 0,
       "De accusatief meervoud is rosas. Rosae kan genitief of datief enkelvoud en nominatief of vocatief meervoud zijn."),
    sleep("Vul in: Servus [[domino]] vinum dat. Atrium [[villae]] magnum est.",
          ["dominum", "villam"],
          "Aan de heer: datief domino. Van het huis: genitief villae."),
    mk("Hoe zegt de moeder het als ze Tullius zou aanspreken?", ["Tulli", "Tullie", "Tullium", "Tullio"], 0,
       "Woorden op -ius krijgen in de vocatief -i: Tullius wordt Tulli, Iulius wordt Iuli."),
    mk("Wat betekent columbae tuae laetae sunt?", ["jouw duiven zijn blij", "de duif van jou is blij", "geef jouw duiven voedsel", "jouw duiven zijn hongerig"], 0,
       "Columbae is hier nominatief meervoud, want sunt (zijn) is meervoud."),
    mk("Welke naamval past bij: de vriend VAN de dochter?", ["genitief: filiae", "datief: filiae", "accusatief: filiam", "vocatief: filia"], 0,
       "Van de dochter is genitief. Filiae is ook datief, maar die betekent aan de dochter."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["dominus", "dominant"], ["vinum", "wijn"], ["pluvia", "pluviometer (regenmeter)"], ["mater", "maternaal"]],
           ["familie"],
           "Familie komt van familia, dat staat niet in de lijst. Ook het woord wijn komt van het Latijn: de Romeinen brachten wijnbouw naar onze streken."),
    volgorde("Zet de woorden in een juiste Latijnse zin: de slaaf geeft de heer water.",
             ["Servus", "domino", "aquam", "dat"],
             "Onderwerp (nominatief), meewerkend voorwerp (datief), lijdend voorwerp (accusatief) en de persoonsvorm achteraan."),
    open_("Beschrijf in een paar zinnen hoe een rijk Romeins huis eruitzag, met de Latijnse namen van de kamers.",
          "Vooraan was het atrium, een grote hal met een opening in het dak. Daaronder stond het impluvium, een bekken voor regenwater. In het triclinium lagen de gasten op ligbedden om te eten. Rijke huizen hadden ook een tuin.",
          "Gebruik minstens atrium, impluvium en triclinium."),
]
