# -*- coding: utf-8 -*-
from _b import *

TITEL = "Het deelwoord (participium): Horatius Cocles op de brug"
BRON = EIGEN + " Het verhaal van Horatius Cocles staat bij Livius, Ab urbe condita II, 10."
INLEIDING = ("Waar gaat het over? Je leert de twee deelwoorden: het participium praesens (lopend, terwijl hij loopt) en het participium perfectum (gered, nadat hij gered was). "
             "Het tekstje vertelt een beroemd verhaal uit de vroege geschiedenis van Rome: Horatius Cocles houdt in zijn eentje de vijand tegen op een brug over de Tiber.")
UITLEG = ("Participium praesens: amans, amantis (liefhebbend), monens, regens, capiens, audiens. Het gaat zoals de derde verbuiging: amantem, amantes. "
          "Het zegt dat iets tegelijk gebeurt: Romani fugientes = de Romeinen, die aan het vluchten waren.\n\n"
          "Participium perfectum: amatus, -a, -um (bemind), monitus, rectus, captus, auditus. Het is de vierde stamtijd en gaat zoals bonus. "
          "Het is meestal passief en zegt dat iets eerder gebeurde: Horatius servatus = Horatius, die gered was. Bij een deponens is het actief: hortatus = die had aangespoord.\n\n"
          "Een participium congrueert met zijn woord, zoals een bijvoeglijk naamwoord. Vertaal het vaak met een bijzin: Hostes venientes videns = toen hij de vijanden zag komen.")
TEKST = ("Olim Etrusci Romam oppugnabant. Romani fugientes in urbem currebant. Solus Horatius Cocles in ponte stabat. "
         "Hostes venientes videns, Romanos monuit: 'Pontem post me delete!' Romani, verbis eius moti, pontem deleverunt. "
         "Interea Horatius hostes appropinquantes solus sustinebat. Tandem Horatius armatus in Tiberim desiluit et ad Romanos natavit. "
         "Romani Horatium natantem laeti viderunt. Horatius servatus a civibus laudatus est. Statua Horatii in comitio posita est.")
WOORDEN = Wl(
    ("Etrusci", "de Etrusken, een volk ten noorden van Rome"),
    ("oppugnabant", "vielen aan (oppugnare)"),
    ("currebant", "liepen (currere)"),
    ("Solus", "alleen"),
    ("ponte", "de brug (pons, pontis)"),
    ("stabat", "stond (stare)"),
    ("delete", "breek af!, vernietig! (delere)"),
    ("verbis", "door de woorden (verbum)"),
    ("moti", "bewogen, aangezet (movere, motum)"),
    ("Interea", "intussen"),
    ("sustinebat", "hield tegen (sustinere)"),
    ("Tandem", "eindelijk, ten slotte"),
    ("armatus", "gewapend, met zijn wapens"),
    ("desiluit", "sprong naar beneden (desilire)"),
    ("civibus", "de burgers (civis)"),
    ("comitio", "het comitium, de vergaderplaats bij het forum"),
)
VRAGEN = [
    mk("Wat is fugientes?", ["participium praesens", "participium perfectum", "infinitief", "imperatief"], 0,
       "Fugiens, fugientis: vluchtend. De -nt- is het teken van het participium praesens."),
    mk("Wat is servatus?", ["participium perfectum", "participium praesens", "perfectum actief", "futurum"], 0,
       "Servo, servare, servavi, servatum: servatus is de vierde stamtijd, het participium perfectum. Gered."),
    sorteer("Participium praesens of perfectum?", ["praesens", "perfectum"],
            [["venientes", "praesens"], ["moti", "perfectum"], ["videns", "praesens"], ["armatus", "perfectum"], ["natantem", "praesens"], ["positus", "perfectum"]],
            "Praesens: -ns, -ntis. Perfectum: de vierde stamtijd, op -tus of -sus, zoals bonus."),
    keuze("Het participium praesens zegt dat iets [[*tegelijk|eerder|later]] gebeurt, het participium perfectum dat iets [[*eerder|tegelijk|later]] gebeurde.",
          "Romani fugientes: terwijl ze vluchtten. Horatius servatus: nadat hij gered was."),
    tabel("Klopt dit?",
          [("Een participium congrueert met zijn woord.", J), ("Het participium praesens gaat zoals de derde verbuiging.", J), ("Het participium perfectum is de vierde stamtijd.", J),
           ("Een participium perfectum is altijd actief.", F), ("Amans betekent bemind.", F), ("Een participium heeft geen naamval.", F)],
          "Het participium perfectum is meestal passief, behalve bij deponentia. Amans betekent liefhebbend. Een participium heeft wel een naamval, zoals een bijvoeglijk naamwoord."),
    mk("Hoe vertaal je Hostes venientes videns het best?", ["Toen hij de vijanden zag komen", "De vijanden zagen hem komen", "Nadat de vijanden gekomen waren", "De komende vijanden zien"], 0,
       "Videns hoort bij Horatius (hij zag), venientes bij hostes (die kwamen). Een bijzin met toen maakt het vlot Nederlands."),
    mk("Waarom breken de Romeinen de brug af?", ["Horatius had het hen gevraagd.", "De brug was al half ingestort.", "De Etrusken wilden de brug.", "De consul gaf dat bevel."], 0,
       "Pontem post me delete! en Romani, verbis eius moti: bewogen door zijn woorden."),
    mk("Naar wie verwijst eius in verbis eius moti?", ["Horatius", "de Etrusken", "de Romeinen", "de Tiber"], 0,
       "Eius: van hem, de woorden van Horatius. Hij had net gesproken."),
    tabel("Klopt dit volgens de tekst?",
          [("De Etrusken vielen Rome aan.", J), ("Horatius stond alleen op de brug.", J), ("Horatius zwom met zijn wapens naar de Romeinen.", J),
           ("Horatius vluchtte met de anderen de stad in.", F), ("Horatius verdronk in de Tiber.", F), ("De Etrusken bouwden een beeld van Horatius.", F)],
          "Horatius bleef op de brug (solus in ponte stabat). Hij zwom veilig terug. De Romeinen zetten een beeld van hem op."),
    mk("Wat deed Horatius toen de brug brak?", ["Hij sprong in de Tiber en zwom terug.", "Hij liep over naar de kant van de Etrusken.", "Hij bleef op een stuk van de brug staan.", "Hij vluchtte langs de oever naar de zee."], 0,
       "In Tiberim desiluit et ad Romanos natavit: hij sprong in de Tiber en zwom naar de Romeinen."),
    mk("Hoe vertaal je Romani Horatium natantem laeti viderunt?", ["De Romeinen zagen blij hoe Horatius zwom.", "Horatius zag blij de zwemmende Romeinen.", "De blije Romeinen zwommen naar Horatius.", "De Romeinen zagen dat Horatius gered was."], 0,
       "Natantem is accusatief en hoort bij Horatium: Horatius, terwijl hij zwom. Laeti hoort bij Romani."),
    mk("Hoe beloonden de Romeinen Horatius?", ["Ze zetten een beeld van hem op.", "Ze maakten hem de nieuwe koning.", "Ze gaven hem een groot schip.", "Ze bouwden een brug met zijn naam."], 0,
       "Statua Horatii in comitio posita est. Livius vertelt ook dat hij zoveel land kreeg als hij in één dag kon omploegen."),
    sleep("Vul in: Romani [[fugientes]] in urbem currebant. Horatius [[servatus]] laudatus est.",
          ["fugientem", "servati"],
          "Fugientes congrueert met Romani (nominatief meervoud). Servatus congrueert met Horatius (nominatief enkelvoud)."),
    mk("Waarom staat er moti en niet motus in Romani, verbis eius moti?", ["Het hoort bij Romani.", "Moti is een datief bij eius.", "Het hoort bij het woord verbis.", "Moti is een imperatief meervoud."], 0,
       "Het participium congrueert met het woord waarbij het hoort. Romani is nominatief meervoud mannelijk, dus moti."),
    mk("Wat betekent laudatus est?", ["hij is geprezen", "hij heeft geprezen", "hij prijst", "hij zal prijzen"], 0,
       "Participium perfectum met esse: perfectum passief. Hij is geprezen door de burgers."),
    mk("Wat is het participium praesens van audire?", ["audiens", "auditus", "audiet", "audire"], 0,
       "Audiens, audientis: horend. Ons woord audiëntie komt ervan: een ontvangst waarbij iemand je aanhoort."),
    mk("Wat is dit verhaal van Horatius Cocles voor de Romeinen?", ["een voorbeeld van moed", "een grap over een domme soldaat", "een verslag van een verloren oorlog", "een gebed aan de god van de rivier"], 0,
       "Livius vertelt zulke verhalen om te tonen hoe een goede Romein zich gedraagt: dapper en trouw aan zijn stad."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["pons", "ponton"], ["civis", "civiel"], ["solus", "solo"], ["movere", "motief"]],
           ["brug"],
           "Brug is een Germaans woord. Een ponton is een drijvend platform, een soort brug op het water."),
    volgorde("Zet het verhaal in de juiste volgorde.",
             ["de Etrusken vallen Rome aan", "Horatius blijft alleen op de brug", "hij vraagt de brug af te breken", "hij springt in de Tiber", "hij wordt geprezen en krijgt een standbeeld"],
             "Interea (intussen) en tandem (eindelijk) helpen je de volgorde te volgen."),
    open_("Horatius is een held voor de Romeinen. Wie is voor jou een held, en lijkt die op Horatius?",
          "Bijvoorbeeld: een brandweerman die mensen redt, omdat hij net als Horatius zijn leven waagt om anderen te beschermen. Een verschil is dat een held vandaag niet hoeft te vechten.",
          "Er is geen enkel juist antwoord."),
]
