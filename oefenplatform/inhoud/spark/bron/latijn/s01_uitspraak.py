# -*- coding: utf-8 -*-
from _b import *

TITEL = "Latijn lezen: uitspraak, klemtoon en Latijn in onze taal"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Latijn is de taal van de oude Romeinen. Je leert het vooral om teksten te lezen. "
             "In dit eerste hoofdstuk leer je Latijnse woorden juist uitspreken en zie je hoeveel Latijn er nog in het Nederlands, Frans en Engels zit.")
UITLEG = ("Zo spreek je Latijn uit. De c klinkt altijd als k: Cicero zeg je als Kikero. De g klinkt altijd hard, zoals in het Engelse go. "
          "De v klinkt als een w: via zeg je als wia. Qu klinkt als kw. Ae klinkt als ai (Caesar = Kaisar), oe als oi, au als in het Nederlandse au. "
          "Een i vooraan een woord, voor een klinker, klinkt als j: iam = jam.\n\n"
          "Zo leg je de klemtoon. Een woord van twee lettergrepen krijgt de klemtoon vooraan: RO-ma. Bij langere woorden kijk je naar de voorlaatste lettergreep. "
          "Is die lang, dan krijgt die de klemtoon: a-MĪ-cus. Is die kort, dan schuift de klemtoon één lettergreep naar voren: DO-mi-nus. "
          "Het streepje op een klinker (ā, ē, ī, ō, ū) toont dat hij lang is. In gewone teksten staat dat streepje er niet.\n\n"
          "Latijn in onze taal. Veel woorden komen uit het Latijn: aqua (water) geeft aquarium, schola (school) geeft school, murus (muur) geeft muur. "
          "Ook in het Frans en Engels: via geeft via, rex (koning) geeft roi, liber (boek) geeft library.")
TEKST = ("Roma est in Italia. Roma magna est. In Roma sunt viae et templa. In foro sunt multi homines. "
         "Ibi Marcus ambulat. Marcus est puer Romanus. Marcus aquam portat. Aqua bona est. "
         "Iulia est puella Romana. Iulia in schola est. Iulia librum legit. Magister Iuliam laudat.")
WOORDEN = Wl(
    ("magna", "groot"),
    ("viae", "wegen, straten (enkelvoud via)"),
    ("templa", "tempels"),
    ("foro", "het forum, het marktplein"),
    ("homines", "mensen"),
    ("Ibi", "daar"),
    ("ambulat", "wandelt"),
    ("puer", "jongen"),
    ("portat", "draagt"),
    ("puella", "meisje"),
    ("schola", "de school"),
    ("legit", "leest"),
    ("Magister", "de leraar"),
    ("laudat", "prijst"),
)
VRAGEN = [
    mk("Hoe spreek je Cicero uit?", ["Kikero", "Sisero", "Tsjitsjero", "Kisero"], 0,
       "De c klinkt in het Latijn altijd als k, ook voor een e of een i."),
    mk("Hoe spreek je via uit?", ["wia", "fia", "via met een Nederlandse v", "bia"], 0,
       "De v klinkt in het Latijn als een w. Via zeg je dus als wia."),
    mk("Hoe klinkt ae in Caesar?", ["als ai", "als ee", "als aa", "als ei"], 0,
       "Ae klinkt als ai: Kaisar. Het Duitse woord Kaiser komt daarvan."),
    tabel("Klopt deze uitspraak?",
          [("Qu in aqua klinkt als kw.", J), ("De g in magister klinkt hard, zoals in het Engelse go.", J),
           ("De i in iam klinkt als j.", J), ("De c in centum klinkt als s.", F), ("Oe in poena klinkt als oe in boek.", F),
           ("De v in vinum klinkt als f.", F)],
          "C klinkt altijd als k, oe klinkt als oi en v als w. Centum zeg je dus als kentum."),
    mk("Waar ligt de klemtoon in Roma?", ["op Ro", "op ma", "op beide gelijk", "nergens"], 0,
       "Een woord van twee lettergrepen krijgt de klemtoon altijd vooraan: RO-ma."),
    mk("De voorlaatste lettergreep van amīcus is lang. Waar ligt de klemtoon?", ["a-MĪ-cus", "A-mi-cus", "a-mi-CUS", "op a en op cus"], 0,
       "Een lange voorlaatste lettergreep krijgt de klemtoon. Het streepje op de ī toont dat die lang is."),
    mk("De voorlaatste lettergreep van dominus is kort. Waar ligt de klemtoon?", ["DO-mi-nus", "do-MI-nus", "do-mi-NUS", "op mi en nus"], 0,
       "Is de voorlaatste lettergreep kort, dan schuift de klemtoon één lettergreep naar voren: DO-mi-nus."),
    koppel("Koppel het Latijnse woord aan het Nederlandse woord dat ervan komt.",
           [["aqua", "aquarium"], ["schola", "school"], ["murus", "muur"], ["magister", "meester"]],
           ["moeder"],
           "Moeder komt niet van een van deze woorden. Het Latijnse woord voor moeder is mater: dat zie je in maternaal."),
    koppel("Koppel het Latijnse woord aan het Engelse of Franse woord dat ervan komt.",
           [["liber (boek)", "library"], ["rex (koning)", "roi"], ["via (weg)", "via"], ["portare (dragen)", "porter"]],
           ["water"],
           "Water is een Germaans woord, zoals het Nederlandse water. Het Latijnse aqua zie je wel in het Franse aquarelle."),
    mk("Wat betekent Roma magna est?", ["Rome is groot.", "Rome is mooi.", "Rome is oud.", "Rome is ver."], 0,
       "Magna betekent groot. Est betekent is."),
    mk("Wat is er volgens de tekst op het forum?", ["veel mensen", "een school", "een tempel van goud", "een rivier"], 0,
       "In foro sunt multi homines: op het forum zijn veel mensen. Multi lijkt op multi- in multimedia: veel."),
    mk("Wat doet Marcus in de tekst?", ["Hij draagt water.", "Hij leest een boek.", "Hij prijst de leraar.", "Hij bouwt een tempel."], 0,
       "Marcus aquam portat: Marcus draagt water. Het is Iulia die een boek leest."),
    tabel("Klopt dit volgens de tekst?",
          [("Iulia is een Romeins meisje.", J), ("Iulia is in de school.", J), ("De leraar prijst Iulia.", J),
           ("Marcus is een Romeinse leraar.", F), ("Het water is slecht.", F), ("Rome ligt in Griekenland.", F)],
          "Marcus is puer Romanus, een Romeinse jongen. Aqua bona est: het water is goed. Roma est in Italia."),
    keuze("Puella betekent [[*meisje|jongen|leraar]] en puer betekent [[*jongen|meisje|vader]].",
          "Puella is het meisje, puer de jongen. Het Nederlandse woord puber komt van dezelfde stam."),
    mk("Welk Nederlands woord komt van portare (dragen)?", ["portemonnee", "portretfotograaf", "poortwachter", "portaalsite"], 0,
       "Een portemonnee draagt je geld: het komt via het Frans porter (dragen) en monnaie (munt). Poort en portaal komen van porta (deur), een ander Latijns woord. Portret komt van een heel ander werkwoord."),
    mk("Welk woord heeft hetzelfde Latijnse woord als stam als laudat (prijst)?", ["laudatio, een lofrede", "lauwerkrans voor de winnaar", "luidspreker in de zaal", "laadperron aan de haven"], 0,
       "Een laudatio is een lofrede, bijvoorbeeld bij een eredoctoraat. Lauwerkrans komt van laurus, de laurier."),
    tabel("Is het Nederlandse woord afgeleid van het Latijnse woord ernaast?",
          [("ambulance, van ambulare (wandelen)", J), ("lectuur, van legere (lezen)", J), ("magistraat, van magister", J),
           ("hamer, van homo (mens)", F), ("tempo, van templum (tempel)", F), ("foto, van forum", F)],
          "Een ambulance was eerst een rondtrekkend, wandelend hospitaal. Tempo komt van tempus (tijd), foto uit het Grieks."),
    sleep("Vul aan: Iulia in [[schola]] est. Iulia [[librum]] legit.",
          ["templum", "aquam"],
          "Iulia is in de school en leest een boek. Librum is het boek; aquam is het water dat Marcus draagt."),
    mk("Waarom staat er in een gewone Latijnse tekst geen streepje op lange klinkers?", ["De Romeinen schreven die streepjes ook niet.", "Omdat ze dan te moeilijk worden om te lezen.", "Omdat alle klinkers even lang zijn.", "Omdat streepjes alleen in poëzie mogen."], 0,
       "De streepjes zijn een hulpje in leerboeken en woordenlijsten. De Romeinen zelf schreven ze niet."),
    open_("Zoek drie Nederlandse woorden die van een Latijns woord uit de tekst komen, en zeg van welk woord.",
          "Bijvoorbeeld: aquarium van aqua, school van schola, magistraat van magister, lectuur van legit (legere), ambulance van ambulat (ambulare).",
          "Kijk naar de woordenlijst onder de tekst en zoek woorden die je herkent."),
]
