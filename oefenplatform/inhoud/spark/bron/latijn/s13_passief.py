# -*- coding: utf-8 -*-
from _b import *

TITEL = "De lijdende vorm en de handelende persoon: geboorte, huwelijk en dood"
BRON = EIGEN + " Over de levensfasen in Rome: B. Rawson, Children and Childhood in Roman Italy (Oxford, 2003)."
INLEIDING = ("Waar gaat het over? Je leert de lijdende vorm (het passief): niet het onderwerp doet iets, maar er wordt iets met het onderwerp gedaan. "
             "Het tekstje volgt het leven van Claudia, van haar geboorte tot haar huwelijk, en vertelt hoe Romeinen hun doden begroeven.")
UITLEG = ("Bedrijvend: Mater filiam curat = de moeder verzorgt de dochter. Lijdend: Filia a matre curatur = de dochter wordt door de moeder verzorgd.\n\n"
          "Uitgangen van het passief: -or (ik word), -ris (jij wordt), -tur (hij wordt), -mur (wij worden), -mini (jullie worden), -ntur (zij worden).\n"
          "praesens: amor, amaris, amatur, amamur, amamini, amantur.\n"
          "imperfectum: amabar, amabaris, amabatur ... (ik werd ...).\n"
          "futurum: amabor, amaberis, amabitur ... ; regar, regeris, regetur ... (ik zal ... worden).\n"
          "perfectum: participium perfectum met esse: amatus sum (ik ben bemind geweest), amata est (zij is bemind geweest).\n"
          "infinitief: amari, moneri, regi, capi, audiri (bemind worden, ...).\n\n"
          "De handelende persoon (door wie?) staat in de ablatief met a of ab: a patre = door de vader. "
          "Gaat het om een ding, dan staat de ablatief zonder voorzetsel: dat is het middel. Manibus tollitur = hij wordt met de handen opgetild.")
TEKST = ("In familia Claudiorum filia nata est. Infans a patre manibus tollitur. Sic pater dicit: 'Haec filia mea est.' "
         "Octavo die infanti nomen datur: Claudia vocatur. Lunula ei a matre donatur. Claudia a matre et ab ancillis curatur. "
         "Post multos annos Claudia a iuvene Marco amatur. Claudia Marco in matrimonium datur. Nuptiae in villa celebrantur. Multi amici invitantur. "
         "Eodem anno avus Claudiae mortuus est. Corpus eius a familia ad viam Appiam portatum est. Ibi sepulcrum avi a viatoribus spectatur.")
WOORDEN = Wl(
    ("nata est", "is geboren"),
    ("Infans", "het kind, de baby"),
    ("tollitur", "wordt opgetild (tollere)"),
    ("Sic", "zo"),
    ("dicit", "zegt (dicere)"),
    ("Octavo die", "op de achtste dag (bij jongens was het de negende)"),
    ("infanti", "aan het kind"),
    ("vocatur", "wordt genoemd (vocare)"),
    ("Lunula", "een maanvormig hangertje dat meisjes droegen als bescherming"),
    ("donatur", "wordt geschonken (donare)"),
    ("iuvene", "de jongeman (iuvenis)"),
    ("in matrimonium datur", "wordt ten huwelijk gegeven"),
    ("Nuptiae", "het huwelijksfeest"),
    ("celebrantur", "wordt gevierd (celebrare)"),
    ("invitantur", "worden uitgenodigd (invitare)"),
    ("Eodem anno", "in hetzelfde jaar"),
    ("mortuus est", "is gestorven"),
    ("sepulcrum", "het graf"),
    ("viatoribus", "de reizigers (viator)"),
)
VRAGEN = [
    mk("Wat betekent amatur?", ["hij wordt bemind", "hij bemint", "hij werd bemind", "zij worden bemind"], 0,
       "-tur is de uitgang van het passief bij hij of zij: hij wordt bemind."),
    koppel("Koppel de passieve uitgang aan de persoon.",
           [["-or", "ik word"], ["-ris", "jij wordt"], ["-tur", "hij wordt"], ["-mur", "wij worden"], ["-ntur", "zij worden"]],
           ["ik heb"],
           "De vijfde uitgang, -mini, betekent jullie worden. Ik heb is geen passieve vorm."),
    sorteer("Bedrijvend (actief) of lijdend (passief)?", ["actief", "passief"],
            [["curat", "actief"], ["curatur", "passief"], ["vocant", "actief"], ["vocantur", "passief"], ["dabat", "actief"], ["dabatur", "passief"]],
            "De passieve vormen hebben een r in de uitgang: -tur, -ntur."),
    tabel("Klopt deze vertaling?",
          [("datur: het wordt gegeven", J), ("invitantur: zij worden uitgenodigd", J), ("amabitur: hij zal bemind worden", J),
           ("regi: besturen", F), ("vocatur: hij roept", F), ("portatum est: het draagt", F)],
          "Regi is passieve infinitief: bestuurd worden. Vocatur: hij wordt genoemd. Portatum est: het is gedragen."),
    mk("Hoe vertaal je Infans a patre manibus tollitur?", ["Het kind wordt door de vader met de handen opgetild.", "De vader wordt met de handen door het kind opgetild.", "Het kind tilt de vader op met de handen.", "De vader tilt de handen van het kind op."], 0,
       "Infans is onderwerp, a patre de handelende persoon en manibus het middel."),
    keuze("In a patre staat de handelende persoon in de [[*ablatief|accusatief|genitief]] met het voorzetsel [[*a|in|cum]].",
          "Door wie? A of ab met de ablatief: a patre, ab ancillis."),
    mk("Waarom staat er geen a bij manibus in manibus tollitur?", ["Handen zijn geen persoon maar een middel.", "Manibus is een datief, geen ablatief.", "Na tollitur mag nooit een voorzetsel staan.", "Omdat manibus een meervoud is."], 0,
       "Bij een ding gebruik je de ablatief zonder voorzetsel: waarmee? Bij een persoon zet je a of ab: door wie?"),
    mk("Waarom tilde de vader de baby op?", ["Zo toonde hij dat hij het als zijn kind aanvaardde.", "Zo kon hij zien of het een jongen of meisje was.", "Zo bracht hij het kind naar de tempel.", "Zo wilde hij het kind laten slapen."], 0,
       "Sic pater dicit: Haec filia mea est. Met dat gebaar aanvaardde de vader het kind in de familie."),
    mk("Wanneer kreeg Claudia haar naam?", ["op de achtste dag", "op haar eerste verjaardag", "bij haar huwelijk", "meteen bij de geboorte"], 0,
       "Octavo die infanti nomen datur. Meisjes kregen hun naam op de achtste dag, jongens op de negende."),
    tabel("Klopt dit volgens de tekst?",
          [("Claudia wordt door haar moeder en de slavinnen verzorgd.", J), ("Claudia krijgt een lunula van haar moeder.", J), ("Er worden veel vrienden uitgenodigd op het huwelijk.", J),
           ("Claudia wordt bemind door een oude man.", F), ("Het huwelijksfeest wordt in een tempel gevierd.", F), ("De grootvader wordt in de stad begraven.", F)],
          "Iuvenis is een jongeman. Nuptiae in villa celebrantur. Het graf ligt aan de Via Appia, buiten de stad."),
    mk("Waar begroeven de Romeinen hun doden?", ["langs de wegen buiten de stad", "in de tuin van hun huis", "in de tempel op het forum", "onder de vloer van het atrium"], 0,
       "Begraven binnen de stad was verboden. Daarom lagen de graven langs de grote wegen, zoals de Via Appia."),
    mk("Wat betekent Claudia Marco in matrimonium datur?", ["Claudia wordt aan Marcus ten huwelijk gegeven.", "Claudia geeft Marcus een huwelijksgeschenk.", "Marcus wordt aan Claudia ten huwelijk gegeven.", "Claudia en Marcus geven een huwelijksfeest."], 0,
       "Datur is passief: wordt gegeven. Marco is datief: aan Marcus. Romeinse meisjes trouwden vaak jong, en de familie besliste mee."),
    sleep("Vul in: Claudia ab ancillis [[curatur]]. Multi amici [[invitantur]].",
          ["curat", "invitant"],
          "Claudia ondergaat het (wordt verzorgd): passief curatur. Amici worden uitgenodigd: invitantur."),
    mk("Zet om naar het passief: Pater filiam amat.", ["Filia a patre amatur.", "Filiam pater amatur.", "Pater a filia amatur.", "Filia patrem amat."], 0,
       "Het lijdend voorwerp (filiam) wordt onderwerp (filia), het onderwerp (pater) wordt handelende persoon (a patre)."),
    mk("Wat betekent portatum est?", ["het is gedragen", "het draagt", "het zal gedragen worden", "het werd telkens gedragen"], 0,
       "Het perfectum passief is participium perfectum + esse: portatum est, het is gedragen."),
    mk("Wat is de passieve infinitief van audire?", ["audiri", "audire", "auditur", "audiendi"], 0,
       "Audire is horen, audiri gehoord worden. Bij regere is het regi."),
    mk("Hoe vertaal je amabimini?", ["jullie zullen bemind worden", "wij zullen bemind worden", "jullie worden bemind", "jullie werden bemind"], 0,
       "-bi- toont het futurum, -mini is jullie in het passief."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["infans", "infanterie"], ["nuptiae", "het Franse noces (bruiloft)"], ["invitare", "invitatie"], ["sepulcrum", "sepulture (Frans: begrafenis)"]],
           ["kist"],
           "Kist is via het Germaans uit een ander Latijns woord gekomen, cista. Infanterie was eerst het voetvolk van jonge soldaten."),
    volgorde("Zet de levensfasen van Claudia in de juiste volgorde.",
             ["Claudia wordt geboren", "ze wordt door haar vader opgetild", "ze krijgt haar naam en een lunula", "ze wordt verzorgd door moeder en slavinnen", "ze trouwt met Marcus"],
             "De tekst volgt de tijd: nata est, octavo die, post multos annos."),
    open_("Welke gebruiken bij geboorte, huwelijk of dood uit de tekst lijken op gebruiken van nu?",
          "Bijvoorbeeld: een baby krijgt een naam, en soms een hangertje of medaille. Bij een huwelijk is er een feest met veel vrienden. En er zijn graven die mensen bezoeken. Verschil: nu kiezen mensen zelf met wie ze trouwen.",
          "Er is geen enkel juist antwoord. Noem minstens twee gebruiken."),
]
