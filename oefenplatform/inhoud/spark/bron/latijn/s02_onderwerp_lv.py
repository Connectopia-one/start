# -*- coding: utf-8 -*-
from _b import *

TITEL = "Onderwerp en lijdend voorwerp: nominatief en accusatief (rosa, avus, donum)"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? In het Nederlands zie je aan de plaats in de zin wie iets doet. In het Latijn zie je dat aan de uitgang van het woord. "
             "Je leert de eerste twee naamvallen: de nominatief voor het onderwerp en de accusatief voor het lijdend voorwerp. Het tekstje gaat over een Romeinse familie.")
UITLEG = ("Het onderwerp (wie of wat doet iets?) staat in de nominatief. Het lijdend voorwerp (wie of wat ondergaat het?) staat in de accusatief.\n\n"
          "Drie modellen:\n"
          "rosa (de roos): nominatief rosa, meervoud rosae; accusatief rosam, meervoud rosas.\n"
          "avus (de grootvader): nominatief avus, meervoud avi; accusatief avum, meervoud avos.\n"
          "donum (het geschenk): nominatief donum, meervoud dona; accusatief donum, meervoud dona.\n\n"
          "Let op: bij donum zijn nominatief en accusatief gelijk. Dan moet je uit de zin afleiden wat onderwerp is.\n\n"
          "De persoonsvorm staat vaak achteraan. Eindigt hij op -t, dan is het onderwerp enkelvoud. Eindigt hij op -nt, dan is het meervoud.\n\n"
          "Het Latijn heeft geen lidwoord. Rosa kan dus de roos of een roos betekenen. Kies wat in het Nederlands het best past.")
TEKST = ("Familia Romana in villa habitat. Avus et avia in villa habitant. Avus hortum curat. Avia rosas amat. "
         "Filius Quintus equum habet. Quintus equum amat. Filia Cornelia columbam habet. "
         "Hodie avus et avia dona dant. Avus Quinto gladium ligneum dat. Cornelia rosam portat. "
         "Servi cenam parant. Familia laeta est.")
WOORDEN = Wl(
    ("Familia", "de familie, het gezin (met de slaven erbij)"),
    ("villa", "de villa, het landhuis"),
    ("habitat", "woont"),
    ("avia", "de grootmoeder"),
    ("hortum", "van hortus, de tuin"),
    ("curat", "verzorgt"),
    ("amat", "houdt van"),
    ("Filius", "de zoon"),
    ("equum", "van equus, het paard"),
    ("habet", "heeft"),
    ("Filia", "de dochter"),
    ("columbam", "van columba, de duif"),
    ("Hodie", "vandaag"),
    ("dant", "geven"),
    ("Quinto", "aan Quintus"),
    ("gladium", "van gladius, het zwaard"),
    ("ligneum", "houten"),
    ("Servi", "de slaven"),
    ("cenam", "van cena, het avondmaal"),
    ("parant", "maken klaar"),
    ("laeta", "blij"),
)
VRAGEN = [
    mk("In welke naamval staat het onderwerp?", ["nominatief", "accusatief", "genitief", "datief"], 0,
       "Het onderwerp staat in de nominatief: Avus hortum curat. Avus is het onderwerp."),
    mk("In welke naamval staat het lijdend voorwerp?", ["accusatief", "nominatief", "vocatief", "ablatief"], 0,
       "Het lijdend voorwerp staat in de accusatief: Avia rosas amat. Rosas is het lijdend voorwerp."),
    sorteer("Nominatief of accusatief?", ["nominatief", "accusatief"],
            [["rosa", "nominatief"], ["rosam", "accusatief"], ["avi", "nominatief"], ["avos", "accusatief"], ["rosae", "nominatief"], ["avum", "accusatief"]],
            "Rosa en rosae, avus en avi zijn nominatief. Rosam, rosas, avum en avos zijn accusatief: de m of de s achteraan is het teken."),
    tabel("Klopt deze vorm?",
          [("Rosas is accusatief meervoud van rosa.", J), ("Avum is accusatief enkelvoud van avus.", J), ("Dona is nominatief én accusatief meervoud van donum.", J),
           ("Avi is accusatief meervoud van avus.", F), ("Rosae is accusatief enkelvoud van rosa.", F), ("Donum kan nooit onderwerp zijn.", F)],
          "Avi is nominatief meervoud, de accusatief meervoud is avos. Rosae is nominatief meervoud. Donum kan wel onderwerp zijn: nominatief en accusatief zijn gelijk."),
    mk("Wat is het onderwerp in Avia rosas amat?", ["Avia", "rosas", "amat", "er is geen onderwerp"], 0,
       "Avia staat in de nominatief en doet iets: de grootmoeder houdt van rozen."),
    mk("Wat is het lijdend voorwerp in Quintus equum habet?", ["equum", "Quintus", "habet", "er is geen lijdend voorwerp"], 0,
       "Equum is accusatief van equus: Quintus heeft een paard."),
    mk("Hoe vertaal je Avia rosas amat?", ["De grootmoeder houdt van rozen.", "De rozen houden van de grootmoeder.", "De grootvader houdt van een roos.", "De grootmoeder geeft rozen."], 0,
       "Avia is onderwerp, rosas lijdend voorwerp. In het Latijn staat het werkwoord achteraan; in het Nederlands zet je het vooraan."),
    keuze("In Avus et avia in villa habitant eindigt habitant op [[*-nt|-t|-s]], want het onderwerp is [[*meervoud|enkelvoud|een lijdend voorwerp]].",
          "Avus et avia zijn twee personen samen: daarom habitant met -nt, zij wonen."),
    tabel("Klopt dit volgens de tekst?",
          [("De familie woont in een villa.", J), ("De grootvader verzorgt de tuin.", J), ("Cornelia heeft een duif.", J),
           ("Quintus heeft een duif.", F), ("De grootmoeder maakt het avondmaal klaar.", F), ("De familie is verdrietig.", F)],
          "Quintus heeft een paard. De slaven (servi) maken het avondmaal klaar. Familia laeta est: de familie is blij."),
    mk("Wat geeft de grootvader aan Quintus?", ["een houten zwaard", "een jong wit paard", "een tamme grijze duif", "een rode roos uit de tuin"], 0,
       "Avus Quinto gladium ligneum dat: de grootvader geeft Quintus een houten zwaard. Ligneum zie je terug in lignine, de houtstof."),
    mk("Wie maken het avondmaal klaar?", ["de slaven", "de grootouders", "Quintus en Cornelia", "de buren"], 0,
       "Servi cenam parant. Servi is nominatief meervoud van servus, net als avi van avus. In een Romeinse familia hoorden de slaven erbij."),
    sleep("Vul de juiste vorm in: Cornelia [[rosam]] portat. [[Servi]] cenam parant.",
          ["rosa", "servos"],
          "Rosam is lijdend voorwerp en staat in de accusatief. Servi is onderwerp en staat in de nominatief."),
    mk("Waarom kan donum in een zin zowel onderwerp als lijdend voorwerp zijn?", ["Nominatief en accusatief zijn bij donum gelijk.", "Donum is een werkwoord en dus geen naamwoord.", "Donum heeft in het Latijn altijd een lidwoord nodig.", "Donum staat in een Latijnse zin altijd vooraan."], 0,
       "Bij het model donum zijn nominatief en accusatief gelijk: donum en dona. De betekenis van de zin beslist dan."),
    mk("Hoe vertaal je Hodie avus et avia dona dant?", ["Vandaag geven grootvader en grootmoeder geschenken.", "Vandaag geeft de grootvader een geschenk aan grootmoeder.", "Vandaag krijgen de grootouders geschenken.", "Vandaag kopen de grootouders geschenken."], 0,
       "Avus et avia is het onderwerp, dona het lijdend voorwerp en dant betekent geven."),
    mk("Welke vorm hoort in: Avia ... curat (de grootmoeder verzorgt de rozen)?", ["rosas", "rosae", "rosa", "rosam"], 0,
       "De rozen ondergaan het: lijdend voorwerp, meervoud, dus accusatief meervoud rosas. Rosam is enkelvoud."),
    mk("Welke vorm hoort in: ... equum amant (de grootvaders houden van het paard)?", ["Avi", "Avos", "Avum", "Avus"], 0,
       "Het onderwerp staat in de nominatief, en meervoud: avi. Amant met -nt toont dat het onderwerp meervoud is."),
    koppel("Koppel het Latijnse woord aan een Nederlands woord dat ervan komt.",
           [["familia", "familie"], ["filius", "filiaal"], ["equus", "het Engelse equestrian (ruiter)"], ["columba", "colombofiel"]],
           ["villa"],
           "Een filiaal is als een dochter van de hoofdzaak. Een colombofiel is een duivenmelker. Villa staat er als extra: dat woord is in het Nederlands gewoon villa gebleven."),
    mk("Wat betekent laeta in Familia laeta est?", ["blij", "groot", "rijk", "moe"], 0,
       "Laetus, laeta betekent blij. De voornaam Leticia komt van laetitia, blijdschap."),
    volgorde("Zet de woorden in een juiste Latijnse zin: de dochter heeft een duif.",
             ["Filia", "columbam", "habet"],
             "Onderwerp vooraan, lijdend voorwerp in de accusatief, en de persoonsvorm achteraan: Filia columbam habet."),
    open_("Waarom kan je in het Latijn de woorden in een zin door elkaar zetten, en in het Nederlands niet?",
          "In het Latijn zie je aan de uitgang (nominatief of accusatief) wie onderwerp en wie lijdend voorwerp is. In het Nederlands zie je dat vooral aan de plaats in de zin.",
          "Denk aan Avia rosas amat en Rosas avia amat: betekenen die iets anders?"),
]
