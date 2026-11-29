# -*- coding: utf-8 -*-
from _b import *

TITEL = "De accusativus met infinitivus: een brief uit Athene"
BRON = EIGEN + " Rijke Romeinse jongens gingen vaak in Athene studeren, zoals Marcus, de zoon van Cicero (Cicero, De officiis I, 1)."
INLEIDING = ("Waar gaat het over? Na woorden als zeggen, denken, weten en horen gebruikt het Latijn een speciale constructie: de accusativus met infinitivus, kortweg AcI. "
             "Het tekstje is een brief van Marcus, die in Athene studeert, aan zijn vader in Rome.")
UITLEG = ("Nederlands: Hij zegt dat ik goed leer. Latijn: Dicit me bene discere. Letterlijk: hij zegt mij goed leren.\n\n"
          "Zo herken je een AcI:\n"
          "1. Er staat een werkwoord van zeggen, denken, weten, horen of zien: dicit, putat, scit, audit, videt, narrat, scribit, sperat.\n"
          "2. Daarna komt een accusatief (het onderwerp van de bijzin) en een infinitief (de persoonsvorm van de bijzin).\n"
          "3. Vertaal met dat: Puto Graecos doctissimos esse = ik denk dat de Grieken heel geleerd zijn.\n\n"
          "Let op: se in een AcI verwijst naar het onderwerp van de hoofdzin. Magister dicit se laetum esse = de leraar zegt dat hij (zelf) blij is. "
          "Met eum zou het over iemand anders gaan.\n"
          "Het naamwoordelijk gezegde staat ook in de accusatief: te sollicitum esse = dat jij ongerust bent.")
TEKST = ("Marcus patri suo salutem dicit. Pater carissime, scio te de me sollicitum esse. Sed audi: ego valeo. Athenis nunc sum. "
         "Magister meus dicit me bene discere. Magister etiam dicit se laetum esse. Puto Graecos doctissimos esse. "
         "Heri nuntius narravit naves multas in portu esse. Itaque hanc epistulam tibi mitto. Spero te et matrem valere. Vale!")
WOORDEN = Wl(
    ("salutem dicit", "groet (letterlijk: zegt gezondheid)"),
    ("carissime", "liefste, zeer dierbare"),
    ("scio", "ik weet (scire)"),
    ("de me", "over mij"),
    ("sollicitum", "ongerust"),
    ("valeo", "ik ben gezond, het gaat goed met me (valere)"),
    ("Athenis", "in Athene"),
    ("discere", "leren"),
    ("Puto", "ik denk (putare)"),
    ("Graecos", "de Grieken"),
    ("epistulam", "van epistula, de brief"),
    ("mitto", "ik stuur (mittere)"),
    ("Spero", "ik hoop (sperare)"),
    ("Vale", "het ga je goed!, dag!"),
)
VRAGEN = [
    mk("Wat betekent AcI?", ["accusativus met infinitivus", "ablativus met imperativus", "accusativus in de imperatief", "actief met infinitief"], 0,
       "Een accusatief als onderwerp en een infinitief als persoonsvorm, na een werkwoord van zeggen, denken of weten."),
    mk("Hoe vertaal je Dicit me bene discere?", ["Hij zegt dat ik goed leer.", "Hij zegt mij goed te leren.", "Ik zeg dat hij goed leert.", "Hij zegt: leer goed!"], 0,
       "Me is onderwerp, discere de persoonsvorm van de bijzin. In het Nederlands vertaal je met dat."),
    tabel("Kan er na dit werkwoord een AcI volgen?",
          [("dicit (zegt)", J), ("putat (denkt)", J), ("scit (weet)", J), ("ambulat (wandelt)", F), ("currit (loopt)", F), ("dormit (slaapt)", F)],
          "Een AcI volgt na werkwoorden van zeggen, denken, weten, horen of zien. Wandelen, lopen en slapen horen daar niet bij."),
    keuze("In Puto Graecos doctissimos esse is Graecos het [[*onderwerp van de bijzin|lijdend voorwerp van puto|meewerkend voorwerp]] en esse de [[*persoonsvorm van de bijzin|imperatief|hoofdzin]].",
          "Ik denk dat de Grieken heel geleerd zijn. Graecos staat in de accusatief, maar je vertaalt het als onderwerp."),
    mk("Waarom staat doctissimos in de accusatief?", ["Het is naamwoordelijk gezegde bij Graecos.", "Het is lijdend voorwerp van puto.", "Het hoort bij het werkwoord esse als bijwoord.", "Na esse staat altijd een accusatief."], 0,
       "In een AcI staat ook het naamwoordelijk gezegde in de accusatief, want het congrueert met het onderwerp Graecos."),
    mk("Hoe vertaal je Magister dicit se laetum esse?", ["De leraar zegt dat hij blij is.", "De leraar zegt dat Marcus blij is.", "De leraar zegt tegen iedereen: wees blij!", "De blije leraar zegt iets tegen Marcus."], 0,
       "Se verwijst naar het onderwerp van de hoofdzin: de leraar zelf."),
    mk("Wat zou Magister dicit eum laetum esse betekenen?", ["De leraar zegt dat een ander blij is.", "De leraar zegt dat hij zelf blij is.", "De leraar is erg blij met hem.", "Iemand zegt dat de leraar blij is."], 0,
       "Eum verwijst naar een andere persoon dan het onderwerp. Se verwijst naar het onderwerp zelf."),
    mk("Waarom schrijft Marcus de brief?", ["Er liggen schepen in de haven.", "Hij is ziek en wil naar huis.", "Hij heeft geen geld meer.", "Zijn leraar vraagt het hem."], 0,
       "Heri nuntius narravit naves multas in portu esse. Itaque hanc epistulam tibi mitto. Een schip kon de brief naar Italië brengen."),
    tabel("Klopt dit volgens de brief?",
          [("Marcus weet dat zijn vader ongerust is.", J), ("Het gaat goed met Marcus.", J), ("De leraar zegt dat Marcus goed leert.", J),
           ("Marcus is in Rome.", F), ("Marcus vindt de Grieken dom.", F), ("Marcus schrijft aan zijn moeder.", F)],
          "Marcus is Athenis. Hij vindt de Grieken doctissimos. Hij schrijft patri suo, maar groet ook zijn moeder."),
    mk("Hoe begint een Romeinse brief?", ["met de schrijver en salutem dicit", "met de datum en de plaats van schrijven", "met Vale en de naam van de lezer", "met een gebed aan de goden van het huis"], 0,
       "Marcus patri suo salutem dicit: Marcus groet zijn vader. Een brief eindigde met Vale."),
    mk("Wat hoopt Marcus?", ["dat zijn ouders gezond zijn", "dat hij heel snel naar huis mag", "dat zijn leraar altijd tevreden blijft", "dat de schepen morgen vertrekken"], 0,
       "Spero te et matrem valere: ik hoop dat jij en moeder gezond zijn. Ook dat is een AcI, na spero."),
    sleep("Vul in: Scio [[te]] sollicitum esse. Puto Graecos doctos [[esse]].",
          ["tu", "sunt"],
          "In een AcI staat het onderwerp in de accusatief (te) en de persoonsvorm als infinitief (esse)."),
    mk("Hoe zeg je in het Latijn: ik weet dat de brief lang is?", ["Scio epistulam longam esse.", "Scio epistula longa est.", "Scio epistulam longa est.", "Scio epistulae longae esse."], 0,
       "Na scio volgt een AcI: epistulam (accusatief) longam (accusatief) esse (infinitief)."),
    mk("Waarom studeerden rijke Romeinen soms in Athene?", ["Er waren beroemde leraars en filosofen.", "In Rome bestonden er nog geen scholen.", "In Athene was studeren helemaal gratis.", "De keizer verplichtte het aan alle jongens."], 0,
       "Athene was de stad van de filosofie. Ook Cicero stuurde zijn zoon Marcus naar Athene om er te studeren."),
    mk("Welke vertaling van Nuntius narravit naves multas in portu esse is juist?", ["Er waren veel schepen in de haven, vertelde de bode.", "De bode vertelde over de vele schepen op zee.", "Veel schepen in de haven vertelden het aan de bode.", "De bode vertelde in de haven over de schepen."], 0,
       "Narravit is verleden tijd. Dan vertaal je esse ook in de verleden tijd: dat er ... waren."),
    mk("Wat is valeo?", ["ik ben gezond", "ik wil graag", "ik ga weg", "ik weet het"], 0,
       "Valere betekent gezond zijn, het goed maken. Vale! is dus letterlijk: wees gezond! Ons woord valide komt ervan."),
    sorteer("Is het een AcI of niet?", ["AcI", "geen AcI"],
            [["Scio te sollicitum esse.", "AcI"], ["Ego valeo.", "geen AcI"], ["Spero te valere.", "AcI"],
             ["Hanc epistulam tibi mitto.", "geen AcI"], ["Puto Graecos doctos esse.", "AcI"], ["Athenis nunc sum.", "geen AcI"]],
            "Zoek telkens een werkwoord van zeggen, denken, weten of hopen, met een accusatief en een infinitief."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["epistula", "epistel"], ["scire", "science"], ["sperare", "het Franse espérer (hopen)"], ["mittere", "missie"]],
           ["brief"],
           "Brief komt ook uit het Latijn, maar van brevis (kort), niet van een woord in deze lijst."),
    volgorde("Zet de delen van de brief in de juiste volgorde.",
             ["de groet: Marcus patri suo salutem dicit", "Marcus stelt zijn vader gerust", "hij vertelt wat zijn leraar zegt", "hij legt uit waarom hij nu schrijft", "de slotgroet: Vale!"],
             "Een Romeinse brief begint met een groet en eindigt met Vale."),
    open_("Schrijf een kort antwoord van de vader aan Marcus, in het Nederlands. Gebruik minstens één zin met dat erin.",
          "Vader groet Marcus. Ik ben blij dat het goed met je gaat. Je moeder zegt dat ze je mist. Ik hoop dat je hard studeert. Het ga je goed!",
          "Een zin met dat kan je in het Latijn met een AcI schrijven."),
]
