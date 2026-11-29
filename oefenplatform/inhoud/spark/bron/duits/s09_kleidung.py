# -*- coding: utf-8 -*-
from _b import *

TITEL = "Kleidung, Farben und Wetter: kleren, kleuren en het weer"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je leert kleuren, kleren en woorden over het weer en de seizoenen. Je zegt wat je vandaag draagt. "
             "Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Kleuren. rot (rood), blau, gelb (geel), grün, schwarz (zwart), weiß (wit), grau, braun (bruin), rosa, lila (paars), orange.\n\n"
          "Kleren. die Hose (broek), die Jacke (jas), der Pullover, das T-Shirt, das Kleid (jurk), der Rock (rok), die Schuhe (schoenen), die Mütze (muts), der Schal (sjaal), die Handschuhe (handschoenen).\n\n"
          "Wat draag je? Ich trage eine blaue Hose: ik draag een blauwe broek. Tragen verandert bij du en er: du trägst, er trägt. Ich ziehe eine Jacke an: ik trek een jas aan.\n\n"
          "Het weer. Wie ist das Wetter? Hoe is het weer? Die Sonne scheint (de zon schijnt), es regnet (het regent), es schneit (het sneeuwt), es ist windig, es ist kalt, es ist warm. "
          "Seizoenen: der Frühling (lente), der Sommer, der Herbst (herfst), der Winter.")
TEKST = ("Heute ist es kalt und windig. Es ist Herbst und es regnet ein bisschen. Ich trage eine dicke Jacke, einen grauen Pullover und eine schwarze Hose. "
         "Meine Mütze ist rot. Meine Schwester trägt Gummistiefel, denn sie springt gern in Pfützen. "
         "Im Sommer ist es oft warm. Dann trage ich ein T-Shirt und kurze Hosen. Mein Lieblingswetter? Schnee! Im Winter baue ich einen Schneemann.")
WOORDEN = Wl(
    ("kalt", "koud"),
    ("windig", "winderig"),
    ("Herbst", "herfst"),
    ("regnet", "regent"),
    ("dicke Jacke", "dikke jas"),
    ("Mütze", "muts"),
    ("Gummistiefel", "regenlaarzen"),
    ("springt", "springt"),
    ("Pfützen", "plassen"),
    ("kurze Hosen", "korte broek"),
    ("Schnee", "sneeuw"),
    ("Schneemann", "sneeuwman"),
)
VRAGEN = [
    mk("Hoe is het weer vandaag in de tekst?", ["koud en winderig", "warm en zonnig", "het sneeuwt", "warm en winderig"], 0,
       "Heute ist es kalt und windig. Het regent ook een beetje."),
    tabel("Klopt dit volgens de tekst?",
          [("Het is herfst.", J), ("De schrijver draagt een grijze trui.", J), ("De muts is blauw.", F),
           ("De zus draagt regenlaarzen.", J), ("De zus springt niet graag in plassen.", F), ("Het lievelingsweer van de schrijver is zon.", F)],
          "Meine Mütze ist rot: de muts is rood. De zus springt gern, graag, in plassen. Het lievelingsweer is Schnee, sneeuw."),
    koppel("Koppel de kleur aan de vertaling.",
           [["rot", "rood"], ["gelb", "geel"], ["schwarz", "zwart"], ["weiß", "wit"]],
           ["bruin"],
           "Bruin is braun."),
    inv("Typ het Duitse woord voor groen.", ["grün", "grun", "gruen"],
        "Grün: groen. Die Wände sind grün."),
    mk("Wat is die Hose?", ["de broek", "de hoed", "de kous", "de jas"], 0,
       "Die Hose is de broek. Kurze Hosen is een korte broek."),
    koppel("Koppel het kledingstuk aan de vertaling.",
           [["die Jacke", "de jas"], ["das Kleid", "de jurk"], ["die Mütze", "de muts"], ["die Schuhe", "de schoenen"]],
           ["de sokken"],
           "Sokken zijn Socken."),
    mk("Wat betekent Es regnet?", ["Het regent.", "Het sneeuwt.", "Het waait.", "Het is warm."], 0,
       "Regnen is regenen. Es schneit is het sneeuwt."),
    mk("Welk seizoen is der Herbst?", ["de herfst", "de zomer", "de lente", "de winter"], 0,
       "Der Herbst is de herfst. Der Frühling is de lente."),
    keuze("Vul aan: Meine Schwester [[*trägt|tragt|trage]] Gummistiefel.",
          "Tragen krijgt een ä bij du en er, sie, es: sie trägt."),
    inv("Vul aan: ich trage, du ___ (tragen)", ["trägst", "tragst", "traegst"],
        "Du trägst, met ä en -st."),
    tabel("Klopt de vertaling?",
          [("Die Sonne scheint: de zon schijnt.", J), ("Es schneit: het sneeuwt.", J), ("Es ist warm: het is warm.", J),
           ("Es ist kalt: het is heet.", F), ("windig: regenachtig", F), ("der Frühling: de zomer", F)],
          "Kalt is koud, windig is winderig en der Frühling is de lente."),
    mk("Wat bouwt de schrijver in de winter?", ["een sneeuwman", "een kampvuur", "een iglo", "een zandkasteel"], 0,
       "Im Winter baue ich einen Schneemann."),
    mk("Wat draagt de schrijver in de zomer?", ["een T-shirt en een korte broek", "een dikke jas en een muts", "een muts en een warme sjaal", "regenlaarzen en een regenjas"], 0,
       "Im Sommer trage ich ein T-Shirt und kurze Hosen."),
    keuze("Vul aan: Ich trage [[*eine|ein|einen]] Jacke.",
          "Jacke is een die-woord: eine Jacke."),
    mk("Hoe vraag je hoe het weer is?", ["Wie ist das Wetter?", "Wie spät ist es?", "Wo ist das Wetter?", "Was trägst du?"], 0,
       "Das Wetter is het weer. Wie ist das Wetter heute?"),
    inv("Typ het Duitse woord voor sneeuw (zonder lidwoord).", ["Schnee"],
        "Der Schnee: de sneeuw."),
    mk("Waarom draagt de zus regenlaarzen?", ["Ze springt graag in plassen.", "Haar schoenen zijn kapot.", "Het sneeuwt hard.", "Ze gaat naar de zee."], 0,
       "Denn sie springt gern in Pfützen: want ze springt graag in plassen."),
    mk("Welke kleur is lila?", ["paars", "roze", "lichtblauw", "geel"], 0,
       "Lila is paars. Rosa is roze."),
    mk("Wat betekent Ich ziehe einen Pullover an?", ["Ik trek een trui aan.", "Ik doe mijn trui uit.", "Ik koop een trui.", "Ik was mijn trui."], 0,
       "Anziehen is aantrekken. Het stukje an gaat naar het einde van de zin."),
    mk("Welke kleding past bij Es ist kalt?", ["eine Mütze und ein Schal", "kurze Hosen und Sandalen", "ein T-Shirt ohne Ärmel", "eine Sonnenbrille"], 0,
       "Als het koud is, draag je een muts en een sjaal."),
]
