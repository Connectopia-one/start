# -*- coding: utf-8 -*-
from _b import *

TITEL = "Onregelmatige werkwoorden (ire, velle, nolle, malle, ferre, fieri): naar de haven van Ostia"
BRON = EIGEN + " Over Ostia, de haven van Rome: R. Meiggs, Roman Ostia (Oxford, 1973)."
INLEIDING = ("Waar gaat het over? Een paar veelgebruikte werkwoorden gaan niet volgens de vijf vervoegingen. Je kent al esse en posse. "
             "Nu leer je ire (gaan), velle (willen), nolle (niet willen), malle (liever willen), ferre (dragen) en fieri (worden, gebeuren). Marcus gaat met zijn vader naar Ostia, de haven van Rome.")
UITLEG = ("ire (gaan): eo, is, it, imus, itis, eunt. Imperfectum ibam, futurum ibo, perfectum ii. Imperatief i!, ite!\n"
          "velle (willen): volo, vis, vult, volumus, vultis, volunt. Imperfectum volebam, futurum volam, perfectum volui.\n"
          "nolle (niet willen): nolo, non vis, non vult, nolumus, non vultis, nolunt. Imperatief noli!, nolite! (zie hoofdstuk 14).\n"
          "malle (liever willen): malo, mavis, mavult, malumus, mavultis, malunt.\n"
          "ferre (dragen, brengen): fero, fers, fert, ferimus, fertis, ferunt. Perfectum tuli. Passief fertur (wordt gedragen).\n"
          "fieri (worden, gebeuren): fio, fis, fit, fimus, fitis, fiunt. Quid fit? = wat gebeurt er?\n\n"
          "Na velle, nolle en malle volgt vaak een infinitief: ire volo = ik wil gaan. Bij een naam van een stad staat er geen voorzetsel: Ostiam ire = naar Ostia gaan.")
TEKST = ("Marcus cum patre Ostiam ire vult. Pater: 'Cras Ostiam ibimus. Ibi naves magnas videbis.' Marcus: 'Volo naves videre! Sed soror mea ire non vult.' "
         "Soror: 'Nolo ire. Domi manere malo.' Mane pater et Marcus Ostiam eunt. Servus saccum fert. "
         "In portu nautae frumentum ex navibus ferunt. Frumentum in horrea fertur. Marcus: 'Pater, nauta fieri volo!' "
         "Pater ridet: 'Quid fit? Filius meus nauta fieri vult!'")
WOORDEN = Wl(
    ("Ostiam", "naar Ostia, de havenstad van Rome"),
    ("naves", "de schepen (navis)"),
    ("soror", "de zus"),
    ("manere", "blijven"),
    ("Mane", "'s morgens"),
    ("saccum", "van saccus, de zak"),
    ("portu", "de haven (portus)"),
    ("nautae", "de zeelieden (nauta)"),
    ("frumentum", "het graan"),
    ("horrea", "de graanschuren, de pakhuizen (horreum)"),
)
VRAGEN = [
    mk("Wat betekent eunt?", ["zij gaan", "hij gaat", "wij gaan", "jullie gaan"], 0,
       "Eo, is, it, imus, itis, eunt: zij gaan. Pater et Marcus Ostiam eunt."),
    mk("Wat betekent vult?", ["hij wil", "hij gaat", "hij wordt", "hij draagt"], 0,
       "Volo, vis, vult: hij wil. Marcus cum patre Ostiam ire vult."),
    koppel("Koppel de infinitief aan zijn betekenis.",
           [["ire", "gaan"], ["velle", "willen"], ["nolle", "niet willen"], ["malle", "liever willen"], ["ferre", "dragen"], ["fieri", "worden, gebeuren"]],
           ["kunnen"],
           "Kunnen is posse, dat je al eerder leerde."),
    tabel("Klopt deze vertaling?",
          [("ibimus: wij zullen gaan", J), ("nolo: ik wil niet", J), ("fert: hij draagt", J), ("malunt: zij willen niet", F), ("fit: hij gaat", F), ("vis: hij wil", F)],
          "Malunt: zij willen liever. Fit: het gebeurt, hij wordt. Vis: jij wilt."),
    sorteer("Van welk werkwoord is de vorm?", ["ire", "velle", "ferre", "fieri"],
            [["it", "ire"], ["volumus", "velle"], ["ferunt", "ferre"], ["fiunt", "fieri"], ["ibam", "ire"], ["tuli", "ferre"]],
            "Tuli is het perfectum van ferre: ik heb gedragen. Dat moet je van buiten kennen."),
    keuze("In Nolo ire. Domi manere malo zegt de zus dat ze [[*niet wil gaan|niet kan gaan|morgen zal gaan]] en dat ze [[*liever thuis blijft|graag meegaat|thuis moet blijven]].",
          "Nolo: ik wil niet. Malo: ik wil liever. Beide hebben een infinitief bij zich: ire en manere."),
    mk("Waarom staat er geen voorzetsel in Ostiam ire?", ["Bij een stadsnaam laat je in of ad weg.", "Ire heeft nooit een voorzetsel nodig.", "Ostiam is een genitief.", "Omdat Ostia geen stad is."], 0,
       "Bij namen van steden staat de accusatief zonder voorzetsel voor de richting: Romam, Ostiam."),
    mk("Wat zal Marcus volgens zijn vader in Ostia zien?", ["grote schepen", "gladiatoren", "een tempel", "wagenrennen"], 0,
       "Ibi naves magnas videbis: daar zal je grote schepen zien. Videbis is een futurum."),
    tabel("Klopt dit volgens de tekst?",
          [("De zus van Marcus wil niet mee.", J), ("Een slaaf draagt een zak.", J), ("Het graan wordt naar de pakhuizen gebracht.", J),
           ("Marcus wil niet naar Ostia.", F), ("De vader wordt boos op Marcus.", F), ("De zeelieden brengen wijn uit de schepen.", F)],
          "Marcus wil wel (volo naves videre). De vader lacht (ridet). Ze brengen frumentum, graan."),
    mk("Wat dragen de zeelieden uit de schepen?", ["graan", "wijn", "stenen", "wapens"], 0,
       "Nautae frumentum ex navibus ferunt. Rome had veel graan nodig, vooral uit Egypte en Noord-Afrika. Het kwam via Ostia binnen."),
    mk("Wat betekent Frumentum in horrea fertur?", ["Het graan wordt naar de pakhuizen gebracht.", "Men brengt het graan weer uit de pakhuizen.", "Het graan lag al lang in de pakhuizen.", "De pakhuizen dragen al het graan van Rome."], 0,
       "Fertur is passief van ferre: wordt gedragen, wordt gebracht."),
    mk("Wat wil Marcus worden?", ["zeeman", "koopman", "soldaat", "slaaf"], 0,
       "Nauta fieri volo: ik wil zeeman worden. Fieri betekent hier worden."),
    mk("Wat betekent Quid fit?", ["Wat gebeurt er?", "Wat doe jij?", "Wat wil je?", "Wat draag je?"], 0,
       "Fit is van fieri: gebeuren. Quid fit? Wat gebeurt er nu? zegt de vader verbaasd."),
    sleep("Vul in: Marcus naves videre [[vult]]. Servus saccum [[fert]].",
          ["volunt", "ferunt"],
          "Marcus is enkelvoud: vult en fert. Volunt en ferunt zijn meervoud."),
    mk("Welke vorm betekent jullie willen liever?", ["mavultis", "malumus", "vultis", "non vultis"], 0,
       "Malo, mavis, mavult, malumus, mavultis, malunt. Non vultis is jullie willen niet."),
    mk("Hoe zeg je: ga!, tegen meer personen?", ["ite!", "i!", "eunt!", "itis!"], 0,
       "De imperatief van ire is i! (enkelvoud) en ite! (meervoud)."),
    mk("Waarom was Ostia zo belangrijk voor Rome?", ["Via Ostia kwam het voedsel per schip binnen.", "Ostia was de stad waar de keizer woonde.", "In Ostia stond de grootste tempel van Rome.", "Ostia was een gevangenis voor slaven."], 0,
       "Rome ligt niet aan zee. Schepen met graan, olie en wijn legden aan in Ostia, aan de monding van de Tiber. Van daar ging het per boot of kar naar Rome."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["navis", "navigeren"], ["nauta", "nautisch"], ["portus", "porto"], ["ferre", "transfer"]],
           ["zee"],
           "Zee is een Germaans woord. Het Latijnse woord is mare, dat je ziet in maritiem."),
    volgorde("Zet de gebeurtenissen in de juiste volgorde.",
             ["de vader belooft naar Ostia te gaan", "de zus zegt dat ze thuis blijft", "vader en Marcus vertrekken 's morgens", "ze zien hoe het graan wordt uitgeladen", "Marcus wil zeeman worden"],
             "Cras (morgen) en mane ('s morgens) tonen de tijd."),
    open_("Zou jij, net als Marcus, zeeman willen worden in de Romeinse tijd? Waarom wel of niet?",
          "Bijvoorbeeld: ja, omdat je verre landen zoals Egypte kan zien. Of: nee, omdat zeereizen gevaarlijk waren, met stormen en piraten, en schepen soms vergingen.",
          "Er is geen enkel juist antwoord."),
]
