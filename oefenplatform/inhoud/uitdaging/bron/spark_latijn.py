# -*- coding: utf-8 -*-
"""Uitdaging Latijn ✨ Spark (29 november 2026): twintig vragen die alle
hoofdstukken van Latijn Spark door elkaar halen. Iets extra van Connectopia,
niet voor de Examencommissie. Geen nieuwe leerstof: alles staat in
spark/bron/latijn/ (leerplan Klassieke talen 1ste graad, Katholiek Onderwijs
Vlaanderen, oktober 2024).
"""
from ._ex import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_

NIVEAU = "spark"
VAK = "Latijn"
BESTAND = "spark-latijn-uitdaging.json"

VRAGEN = [
    mk("Lees: Romulus, a lupa servatus, urbem novam aedificavit. Wat betekent a lupa servatus?",
       ["gered door een wolvin", "terwijl hij een wolvin redde", "met een geredde wolvin", "die een wolvin had gered"], 0,
       "Servatus is participium perfectum passief, a lupa de handelende persoon: die door een wolvin gered was."),
    sorteer("Welke naamval is het vetgedrukte woord? Servus DOMINI aquam DOMINO dat; DOMINUS SERVUM laudat; 'DOMINE!' clamat servus.",
            ["nominatief", "genitief", "datief", "accusatief", "vocatief"],
            [["domini", "genitief"], ["domino", "datief"], ["dominus", "nominatief"], ["servum", "accusatief"], ["domine", "vocatief"]],
            "De slaaf van de heer geeft water aan de heer; de heer prijst de slaaf; Heer!, roept de slaaf."),
    tabel("Klopt deze vertaling?",
          [("audiebant: zij hoorden", J), ("capiet: hij zal nemen", J), ("laudatus est: hij is geprezen", J), ("hortatur: hij wordt aangespoord", F), ("ibimus: wij gingen", F), ("fortior: het sterkst", F)],
          "Hortatur is een deponens: hij spoort aan. Ibimus is futurum: wij zullen gaan. Fortior is sterker."),
    keuze("Scio Iuliam laetam esse betekent ik weet [[*dat Julia blij is|dat ik blij ben met Julia|Julia blij te maken]]. Het is een [[*accusativus met infinitivus|ablatief van middel|imperatief]].",
          "Na scio volgt een AcI: Iuliam (onderwerp in de accusatief), laetam esse (persoonsvorm als infinitief)."),
    mk("Welke vorm hoort niet bij de derde verbuiging?", ["rosam", "ducem", "corpore", "militibus"], 0,
       "Rosam is de accusatief van rosa, de eerste verbuiging. Ducem, corpore en militibus horen bij de derde."),
    mk("Hoe zeg je: de slavinnen worden door de meesteres geprezen?", ["Ancillae a domina laudantur.", "Ancillae dominam laudant.", "Ancillas domina laudat.", "Ancillae a domina laudant."], 0,
       "Passief: laudantur. De handelende persoon: a domina. Ancillas domina laudat is actief: de meesteres prijst de slavinnen."),
    koppel("Koppel de vorm van ire aan de betekenis.",
           [["eo", "ik ga"], ["eunt", "zij gaan"], ["ibat", "hij ging"], ["ibunt", "zij zullen gaan"], ["ite!", "ga! (meer personen)"]],
           ["hij wil"],
           "Hij wil is vult, van velle."),
    mk("Welke zin is juist?", ["Puellae bonae sunt.", "Puellae boni sunt.", "Puella bonae est.", "Puellas bonas sunt."], 0,
       "Onderwerp in de nominatief, het gezegde congrueert: puellae bonae sunt."),
    sleep("Vul in: Heri Marcus in thermis [[fuit]]. Cras ad Circum [[ibit]].",
          ["erit", "iit"],
          "Gisteren: perfectum van esse, fuit. Morgen: futurum van ire, ibit."),
    mk("Wat betekent Hic gladiator fortissime omnium pugnavit?", ["Deze gladiator vocht het dapperst van allen.", "Die gladiator vocht dapper met allen.", "Deze sterke gladiator vocht tegen allen.", "Alle gladiatoren vochten heel dapper."], 0,
       "Hic is deze, fortissime het bijwoord in de overtreffende trap, omnium van allen."),
    tabel("Klopt dit over de Romeinse wereld?",
          [("De graven lagen langs de wegen buiten de stad.", J), ("Een aquaduct bracht water naar de stad.", J), ("In het Circus Maximus waren wagenrennen.", J),
           ("Vrouwen stemden in de volksvergadering.", F), ("Gladiatoren waren meestal rijke burgers.", F), ("Een libertus was een vrij geboren Romein.", F)],
          "Vrouwen konden niet stemmen. Gladiatoren waren meestal slaven of krijgsgevangenen. Een libertus was een vrijgelaten slaaf."),
    mk("In Marcus amicum suum vocat, sed ille eum non audit verwijst eum naar:", ["Marcus", "de vriend", "een derde persoon", "niemand"], 0,
       "Ille is de vriend (die hoort niet), eum is Marcus, die eerder genoemd werd. Suum verwijst naar het onderwerp Marcus: zijn eigen vriend."),
    mk("Welke vorm van res past in: Multae ... in foro venduntur (veel dingen worden verkocht)?", ["res", "rem", "rerum", "rebus"], 0,
       "Onderwerp, meervoud: nominatief res. Venduntur is passief meervoud."),
    volgorde("Zet de stappen bij een ongeziene tekst in een goede volgorde.",
             ["titel en inleiding lezen", "persoonsvorm en onderwerp zoeken", "signaal- en verwijswoorden volgen", "de tekst samenvatten"],
             "Eerst het geheel, dan de zinnen, dan opnieuw het geheel."),
    mk("Welk Nederlands woord komt van een ander Latijns woord dan de rest?", ["portemonnee", "deporteren", "transport", "portaal"], 3,
       "Portaal komt van porta (deur). Portemonnee, deporteren en transport komen van portare (dragen)."),
    mk("Hoe spreek je Caesar en Cicero uit, zoals de Romeinen zelf?", ["Kaisar en Kikero", "Sesar en Sisero", "Tsjezar en Tsjitsjero", "Kaisar en Sisero"], 0,
       "Ae klinkt als ai en de c altijd als k."),
    mk("Welke zin heeft een deponens?", ["Mercator diu loquitur.", "Mercator diu laudatur.", "Mercator diu clamat.", "Mercator diu vocatur."], 0,
       "Loquitur ziet er passief uit, maar betekent hij spreekt. Laudatur en vocatur zijn gewoon passief: hij wordt geprezen, geroepen."),
    keuze("Leo maior est equo: equo staat in de [[*ablatief|datief|genitief]], en maior is de [[*vergrotende trap van magnus|overtreffende trap van magnus|vergrotende trap van multus]].",
          "Na een vergrotende trap zonder quam staat de ablatief. Magnus, maior, maximus."),
    open_("Welk hoofdstuk van Latijn in Spark vond je het boeiendst, en wat leerde je erin over de Romeinen?",
          "Bijvoorbeeld: het hoofdstuk over de thermen en het circus. Ik leerde dat Romeinen bijna elke dag naar de thermen gingen om te sporten, te baden en vrienden te zien, en dat ze voor een kleur supporterden in de wagenrennen.",
          "Er is geen enkel juist antwoord."),
    mk("Wat is de beste vertaling van Androclus, leonem videns, timebat?", ["Toen Androclus de leeuw zag, was hij bang.", "Androclus, door de leeuw gezien, was bang.", "De leeuw zag Androclus en was bang.", "Androclus zag de bange leeuw."], 0,
       "Videns is participium praesens bij Androclus: terwijl hij de leeuw zag. Leonem is het lijdend voorwerp."),
]
