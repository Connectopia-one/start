# -*- coding: utf-8 -*-
from _b import *

TITEL = "Trappen van vergelijking en bijwoorden: gladiatoren in de arena"
BRON = EIGEN + " Over gladiatoren: K. Hopkins en M. Beard, The Colosseum (Londen, 2005)."
INLEIDING = ("Waar gaat het over? Je leert vergelijken: sterk, sterker, het sterkst. Je leert ook bijwoorden maken: dapper vechten, snel lopen. "
             "Het tekstje speelt in het amfitheater, waar twee gladiatoren tegen elkaar vechten.")
UITLEG = ("De trappen van vergelijking: stellende trap (fortis, sterk), vergrotende trap (fortior, sterker) en overtreffende trap (fortissimus, de sterkste of heel sterk).\n"
          "Vergrotende trap: -ior (onzijdig -ius), gaat verder als de derde verbuiging: fortior, fortioris.\n"
          "Overtreffende trap: -issimus, -a, -um, gaat zoals bonus. Woorden op -er krijgen -rimus: celer, celerrimus (snelst). Facilis en similis krijgen -limus: facillimus.\n\n"
          "Onregelmatig: bonus, melior, optimus (goed, beter, best); malus, peior, pessimus (slecht); magnus, maior, maximus (groot); parvus, minor, minimus (klein); multi, plures, plurimi (veel).\n\n"
          "Vergelijken: fortior quam Spartacus = sterker dan Spartacus. Zonder quam staat het woord in de ablatief: fortior Spartaco. Zo is ook similis (gelijkend op) met een datief.\n"
          "De overtreffende trap kan ook absoluut zijn: fortissimus = zeer sterk.\n\n"
          "Bijwoorden: bij bonus-woorden -e (longe, ver), bij de derde verbuiging -(i)ter (fortiter, dapper; celeriter, snel). "
          "Vergrotende trap -ius (fortius), overtreffende trap -issime (fortissime). Onregelmatig: bene, melius, optime (goed, beter, best).")
TEKST = ("Hodie in amphitheatro magna turba est. Duo gladiatores in arenam veniunt. Flamma est fortissimus gladiator Romae. Celadus est celerior quam Flamma, sed minor. "
         "Gladiatores fortiter pugnant. Celadus celerrime currit, Flamma gladium magnum tenet. Turba magna voce clamat. "
         "Post longam pugnam Flamma Celadum vincit. Celadus vulneratus est. Turba clamat: 'Mitte! Bene pugnavit!' "
         "Editor ludorum Celadum servat. Hic est optimus dies huius anni!")
WOORDEN = Wl(
    ("amphitheatro", "het amfitheater, zoals het Colosseum"),
    ("turba", "de menigte"),
    ("gladiatores", "de gladiatoren, zwaardvechters (gladiator)"),
    ("arenam", "van arena, de zandvloer van het amfitheater"),
    ("quam", "dan (bij een vergelijking)"),
    ("tenet", "houdt vast (tenere)"),
    ("voce", "met de stem (vox, vocis)"),
    ("pugnam", "van pugna, het gevecht"),
    ("vulneratus est", "is gewond"),
    ("Mitte", "laat hem gaan!"),
    ("Editor ludorum", "de organisator van de spelen"),
    ("servat", "redt, spaart (servare)"),
    ("huius anni", "van dit jaar"),
)
VRAGEN = [
    mk("Wat is de vergrotende trap van fortis?", ["fortior", "fortissimus", "fortiter", "fortius est"], 0,
       "Vergrotende trap op -ior: fortior, sterker. Fortissimus is de overtreffende trap, fortiter het bijwoord."),
    mk("Wat betekent fortissimus gladiator?", ["de sterkste gladiator", "een sterkere gladiator", "een sterke gladiator", "sterk als een gladiator"], 0,
       "-issimus is de overtreffende trap. Flamma is de sterkste gladiator van Rome."),
    koppel("Koppel de stellende trap aan de overtreffende trap.",
           [["bonus", "optimus"], ["malus", "pessimus"], ["magnus", "maximus"], ["parvus", "minimus"], ["celer", "celerrimus"]],
           ["bonissimus"],
           "Bonissimus bestaat niet: bonus, melior, optimus is onregelmatig. Leer die vormen goed van buiten."),
    tabel("Klopt deze vorm?",
          [("melior is de vergrotende trap van bonus.", J), ("maior betekent groter.", J), ("facillimus is de overtreffende trap van facilis.", J),
           ("minor is de vergrotende trap van magnus.", F), ("celerissimus is de overtreffende trap van celer.", F), ("peior betekent best.", F)],
          "Minor hoort bij parvus. Celer krijgt -rimus: celerrimus. Peior betekent slechter."),
    keuze("Celadus est celerior quam Flamma betekent: Celadus is [[*sneller dan|even snel als|het snelst van]] Flamma. Zonder quam zeg je celerior [[*Flamma, in de ablatief|Flammam, in de accusatief|Flammae, in de genitief]].",
          "Na een vergrotende trap staat quam (dan), of het vergeleken woord in de ablatief. Flamma is hier ablatief, met een lange a."),
    sorteer("Bijvoeglijk naamwoord of bijwoord?", ["bijvoeglijk naamwoord", "bijwoord"],
            [["fortis", "bijvoeglijk naamwoord"], ["fortiter", "bijwoord"], ["celer", "bijvoeglijk naamwoord"], ["celerrime", "bijwoord"], ["optimus", "bijvoeglijk naamwoord"], ["bene", "bijwoord"]],
            "Een bijwoord zegt hoe iets gebeurt (dapper vechten). Een bijvoeglijk naamwoord zegt iets over een naamwoord (een dappere gladiator)."),
    mk("Hoe vertaal je Gladiatores fortiter pugnant?", ["De gladiatoren vechten dapper.", "De gladiatoren zijn heel sterk.", "De sterkste gladiatoren vechten.", "De gladiatoren vechten dapperder."], 0,
       "Fortiter is een bijwoord: dapper, krachtig. Het zegt hoe ze vechten."),
    mk("Wat is het bijwoord van bonus?", ["bene", "bone", "boniter", "melius"], 0,
       "Bonus heeft een onregelmatig bijwoord: bene, goed. Melius is beter, optime best."),
    mk("Wie is sneller, volgens de tekst?", ["Celadus", "Flamma", "ze zijn even snel", "dat staat er niet"], 0,
       "Celadus est celerior quam Flamma, sed minor: sneller, maar kleiner."),
    tabel("Klopt dit volgens de tekst?",
          [("Er is een grote menigte in het amfitheater.", J), ("Flamma wint het gevecht.", J), ("De menigte vraagt om Celadus te sparen.", J),
           ("Celadus is groter dan Flamma.", F), ("Celadus wordt gedood.", F), ("Het gevecht duurt heel kort.", F)],
          "Celadus is minor, kleiner. De organisator spaart hem (servat). Post longam pugnam: na een lang gevecht."),
    mk("Waarom roept de menigte Mitte!?", ["Celadus heeft goed gevochten.", "Flamma heeft vals gespeeld.", "Celadus is de sterkste van de twee.", "De menigte wil naar huis gaan."], 0,
       "Bene pugnavit: hij heeft goed gevochten. Een dappere verliezer kon gespaard worden."),
    mk("Wie beslist dat Celadus blijft leven?", ["de organisator van de spelen", "de gladiator Flamma", "de menigte zelf", "de arts van de gladiatoren"], 0,
       "Editor ludorum Celadum servat. De menigte roept, maar de editor beslist."),
    sleep("Vul in: Flamma est [[fortior]] quam Celadus. Celadus [[celerrime]] currit.",
          ["fortiter", "celerrimus"],
          "Sterker dan: vergrotende trap fortior. Hoe loopt hij? Heel snel: bijwoord celerrime."),
    mk("Wat betekent Hic est optimus dies huius anni?", ["Dit is de beste dag van dit jaar.", "Dit is een goede dag voor dit jaar.", "Dit is een betere dag dan vorig jaar.", "Dit is de laatste dag van dit jaar."], 0,
       "Optimus is de overtreffende trap van bonus: de beste."),
    mk("Wat is de vergrotende trap van het bijwoord fortiter?", ["fortius", "fortior", "fortissime", "fortiterius"], 0,
       "Het bijwoord krijgt -ius in de vergrotende trap: fortius, dapperder. Fortior is het bijvoeglijk naamwoord."),
    mk("Welke vorm past: Flamma est ... omnium (de grootste van allen)?", ["maximus", "maior", "magnissimus", "magnus"], 0,
       "Magnus, maior, maximus. Magnissimus bestaat niet."),
    mk("Wie waren gladiatoren meestal?", ["slaven of krijgsgevangenen", "rijke Romeinen die wilden pronken", "soldaten van het Romeinse leger", "priesters van de oorlogsgod Mars"], 0,
       "De meeste gladiatoren waren slaven of krijgsgevangenen, getraind in een gladiatorenschool. Sommigen werden beroemd, en een enkeling werd vrijgelaten."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["maximus", "maximum"], ["minimus", "minimum"], ["optimus", "optimist"], ["arena", "arena"]],
           ["zwaard"],
           "Zwaard is een Germaans woord. Van gladius (zwaard) komt wel gladiator, en de bloem gladiool, met bladeren als zwaarden."),
    volgorde("Zet de gebeurtenissen in de juiste volgorde.",
             ["de gladiatoren komen de arena in", "ze vechten dapper", "Flamma overwint Celadus", "de menigte roept Mitte!", "de organisator spaart Celadus"],
             "Post longam pugnam zegt wanneer het gevecht beslist wordt."),
    open_("De Romeinen vonden gladiatorengevechten spannend. Wat vind jij ervan, en waarom?",
          "Bijvoorbeeld: ik vind het wreed dat mensen moesten vechten voor het plezier van anderen, soms tot de dood. Ze hadden meestal geen keuze, omdat ze slaaf waren. Voor de Romeinen was het een groot feest en een manier om dapperheid te tonen.",
          "Er is geen enkel juist antwoord. Gebruik iets uit de tekst."),
]
