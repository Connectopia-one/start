# -*- coding: utf-8 -*-
from _b import *

TITEL = "Imperfectum en futurum: naar de thermen en het circus"
BRON = EIGEN + " Over de thermen en de wagenrennen: J. P. V. D. Balsdon, Life and Leisure in Ancient Rome (Londen, 1969)."
INLEIDING = ("Waar gaat het over? Je leert twee nieuwe tijden: het imperfectum (de onvoltooid verleden tijd: hij speelde, hij was aan het spelen) en het futurum (de toekomende tijd: hij zal spelen). "
             "Titus vertelt over zijn bezoek aan de thermen, en over de wagenrennen van morgen.")
UITLEG = ("Imperfectum: het teken is -ba-. amabam, amabas, amabat, amabamus, amabatis, amabant (ik hield van, ...). "
          "Zo ook monebam, regebam, capiebam, audiebam. esse: eram, eras, erat, eramus, eratis, erant. posse: poteram.\n\n"
          "Futurum bij amare en monere: het teken is -b-. amabo, amabis, amabit, amabimus, amabitis, amabunt (ik zal houden van, ...). Zo ook monebo.\n"
          "Futurum bij regere, capere en audire: -am, dan -e-. regam, reges, reget, regemus, regetis, regent. Zo ook capiam, capies en audiam, audies.\n"
          "esse: ero, eris, erit, erimus, eritis, erunt. posse: potero.\n\n"
          "Opgelet: reget is futurum (hij zal besturen), regit is praesens (hij bestuurt). Eén letter maakt het verschil.")
TEKST = ("Heri Titus cum patre in thermis erat. Primo in palaestra ludebant. Deinde in caldario sedebant: aqua calida erat. "
         "Postea in frigidario natabant. Hodie Titus amico narrat: 'Heri in thermis eramus. Cras ad Circum Maximum ambulabimus. "
         "Ibi quadrigas spectabimus. Factio prasina vincet!' Amicus: 'Non vincet! Russata vincet!' 'Videbimus,' inquit Titus.")
WOORDEN = Wl(
    ("Heri", "gisteren"),
    ("patre", "zijn vader"),
    ("thermis", "de thermen, de openbare baden"),
    ("Primo", "eerst"),
    ("palaestra", "de sportplaats in de thermen"),
    ("ludebant", "speelden zij (ludere)"),
    ("Deinde", "daarna"),
    ("caldario", "het caldarium, het warme bad"),
    ("calida", "warm"),
    ("Postea", "later, nadien"),
    ("frigidario", "het frigidarium, het koude bad"),
    ("natabant", "zwommen zij (natare)"),
    ("Cras", "morgen"),
    ("Circum Maximum", "het Circus Maximus, de grote renbaan van Rome"),
    ("quadrigas", "van quadriga, een wagen met vier paarden"),
    ("spectabimus", "zullen we bekijken (spectare)"),
    ("Factio prasina", "de groene ploeg"),
    ("vincet", "zal winnen (vincere)"),
    ("Russata", "de rode ploeg"),
    ("Videbimus", "we zullen zien (videre)"),
)
VRAGEN = [
    mk("Wat is het teken van het imperfectum?", ["-ba-", "-bi-", "-nt-", "-re-"], 0,
       "Het imperfectum heeft -ba-: amabam, monebam, regebam."),
    mk("Wat betekent amabat?", ["hij hield van", "hij zal houden van", "hij houdt van", "zij hielden van"], 0,
       "-ba- is het imperfectum, -t is hij of zij."),
    mk("Wat betekent amabunt?", ["zij zullen houden van", "zij hielden van", "zij houden van", "wij zullen houden van"], 0,
       "Bij amare is -b- (met -bo, -bis, -bit, -bimus, -bitis, -bunt) het teken van het futurum."),
    sorteer("Praesens, imperfectum of futurum?", ["praesens", "imperfectum", "futurum"],
            [["regit", "praesens"], ["regebat", "imperfectum"], ["reget", "futurum"], ["audiunt", "praesens"], ["audiebant", "imperfectum"], ["audient", "futurum"]],
            "Bij regere en audire maakt het futurum een e: reget, audient. Het praesens heeft regit en audiunt."),
    tabel("Klopt deze vertaling?",
          [("eram: ik was", J), ("erunt: zij zullen zijn", J), ("poteramus: wij konden", J), ("erit: hij was", F), ("monebo: ik waarschuwde", F), ("capiam: ik nam", F)],
          "Erit is futurum: hij zal zijn. Monebo en capiam zijn ook futurum: ik zal waarschuwen, ik zal nemen."),
    keuze("Reget betekent [[*hij zal besturen|hij bestuurt|hij bestuurde]], regit betekent [[*hij bestuurt|hij zal besturen|zij besturen]].",
          "Bij regere is de e het teken van het futurum. Let dus goed op elke letter."),
    mk("Waar was Titus gisteren?", ["in de thermen", "in het circus", "op school", "op de markt"], 0,
       "Heri Titus cum patre in thermis erat. Erat is imperfectum van esse: hij was."),
    volgorde("Zet het bezoek aan de thermen in de juiste volgorde.",
             ["sporten in de palaestra", "zitten in het warme bad", "zwemmen in het koude bad"],
             "Primo (eerst), deinde (daarna), postea (later): de woorden zeggen de volgorde. Het warme caldarium kwam vóór het koude frigidarium."),
    mk("Wat is het caldarium?", ["het warme bad", "het koude bad", "de sportplaats", "de kleedkamer"], 0,
       "Calidus betekent warm: aqua calida erat. Het koude bad was het frigidarium, van frigidus (koud)."),
    tabel("Klopt dit volgens de tekst?",
          [("Titus ging met zijn vader naar de thermen.", J), ("Morgen gaan ze naar het Circus Maximus.", J), ("Titus hoopt dat de groene ploeg wint.", J),
           ("In het caldarium was het water koud.", F), ("De vriend is het met Titus eens.", F), ("Titus zwom eerst in het koude bad.", F)],
          "Aqua calida erat: het water was warm. De vriend zegt Non vincet: de rode ploeg zal winnen."),
    mk("Wat zullen ze in het circus bekijken?", ["wagens met vier paarden", "gevechten van gladiatoren", "een toneelstuk met maskers", "dieren uit Afrika"], 0,
       "Ibi quadrigas spectabimus: een quadriga is een wagen met vier paarden. In het Circus Maximus waren wagenrennen."),
    mk("Wat was een factio in het circus?", ["een ploeg met eigen kleur", "een soort paard", "een plaats in het circus", "een prijs voor de winnaar"], 0,
       "Er waren vier ploegen: groen (prasina), rood (russata), wit en blauw. Supporters riepen voor hun kleur, zoals nu voor een voetbalploeg."),
    mk("In welke tijd staat ambulabimus?", ["futurum", "imperfectum", "praesens", "infinitief"], 0,
       "Ambulabimus: wij zullen wandelen. Cras (morgen) past daar ook bij."),
    mk("In welke tijd staat natabant?", ["imperfectum", "futurum", "praesens", "infinitief"], 0,
       "Natabant: zij zwommen. Het teken -ba- toont het imperfectum."),
    sleep("Vul in: Heri in thermis [[eramus]]. Cras quadrigas [[spectabimus]].",
          ["erimus", "spectabamus"],
          "Heri (gisteren) vraagt een verleden tijd: eramus. Cras (morgen) vraagt een futurum: spectabimus."),
    mk("Welke vorm is het futurum van audire, ik?", ["audiam", "audibo", "audiebam", "audio"], 0,
       "Bij audire maak je het futurum met -am: audiam, audies, audiet. Audibo bestaat niet."),
    mk("Wat betekent Videbimus?", ["we zullen zien", "we zagen", "we zien", "jullie zullen zien"], 0,
       "Videre gaat zoals monere: videbo, videbis, ... videbimus, we zullen zien."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["frigidus", "frigo"], ["videre", "video"], ["spectare", "spektakel"], ["vincere", "Vincent"]],
           ["thermos"],
           "Thermos (de fles) en thermen komen van een Grieks woord voor warm. Vincent betekent de overwinnaar."),
    mk("Welke vorm van posse betekent zij zullen kunnen?", ["poterunt", "poterant", "possunt", "potuerunt"], 0,
       "Het futurum van posse is potero, poteris, poterit, ... poterunt. Poterant is imperfectum: zij konden."),
    open_("De Romeinen gingen bijna elke dag naar de thermen. Waarom was dat meer dan alleen een bad?",
          "In de thermen kon je sporten, je wassen, warm en koud baden, maar ook vrienden ontmoeten en praten. Het was een plaats om te ontspannen, zoals nu een sporthal, een zwembad en een café samen.",
          "Denk aan de palaestra, de baden en de mensen die je er ontmoet."),
]
