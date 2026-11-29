# -*- coding: utf-8 -*-
from _b import *

TITEL = "Deponentia en de gebiedende wijs: op de markt, arm en rijk"
BRON = EIGEN + " Over arm en rijk in Rome: J. Toner, Popular Culture in Ancient Rome (Cambridge, 2009)."
INLEIDING = ("Waar gaat het over? Je leert de deponentia: werkwoorden met een passieve vorm, maar een actieve betekenis. "
             "Je leert ook de gebiedende wijs (de imperatief): koop!, kom!, volg me! Het tekstje speelt op een drukke markt, waar een arme man en een rijke man elkaar ontmoeten.")
UITLEG = ("Deponentia hebben passieve uitgangen, maar je vertaalt ze actief. "
          "hortor, hortari (aansporen): hortatur = hij spoort aan, niet hij wordt aangespoord. "
          "Zo ook loquor, loqui (spreken), sequor, sequi (volgen), precor, precari (smeken), conspicor, conspicari (zien, opmerken), vereor, vereri (vrezen), largior, largiri (schenken).\n\n"
          "De imperatief praesens:\n"
          "ama!, amate! (hou van!), mone!, monete!, rege!, regite!, cape!, capite!, audi!, audite!\n"
          "Het enkelvoud is de stam, het meervoud krijgt -te (bij regere en capere -ite). Kort zijn dic! (zeg!), duc! (leid!), fac! (doe!) en fer! (draag!). esse: es!, este! (wees!).\n"
          "Bij deponentia: hortare!, hortamini! (spoor aan!), sequere!, sequimini! (volg!).\n\n"
          "Iets verbieden doe je met noli of nolite en een infinitief: noli timere! = vrees niet!")
TEKST = ("In foro mercatores clamant: 'Emite poma! Emite panem!' Pauper Davus per forum ambulat. Pecuniam non habet. "
         "Mercatorem precatur: 'Da mihi panem, quaeso!' Mercator loquitur: 'Abi! Sine pecunia panem non accipies.' "
         "Tum dives Lucius appropinquat. Lucius pauperem conspicatur. Mercatorem hortatur: 'Da ei panem! Ego pecuniam do.' "
         "Pauper: 'Gratias tibi ago!' Lucius: 'Noli timere. Sequere me!' Pauper Lucium sequitur.")
WOORDEN = Wl(
    ("Emite", "koop! (emere, kopen)"),
    ("poma", "de vruchten, het fruit (pomum)"),
    ("panem", "het brood (panis)"),
    ("Pauper", "de arme"),
    ("Pecuniam", "van pecunia, het geld"),
    ("quaeso", "alsjeblieft"),
    ("Abi", "ga weg! (abire)"),
    ("Sine", "zonder (met ablatief)"),
    ("accipies", "zal je krijgen (accipere)"),
    ("Tum", "dan"),
    ("dives", "de rijke"),
    ("appropinquat", "komt dichterbij (appropinquare)"),
    ("Gratias tibi ago", "ik dank je"),
    ("timere", "vrezen, bang zijn"),
)
VRAGEN = [
    mk("Wat is een deponens?", ["een werkwoord met een passieve vorm en een actieve betekenis", "een werkwoord met een actieve vorm en een passieve betekenis", "een werkwoord dat geen infinitief heeft", "een werkwoord dat alleen in het perfectum bestaat"], 0,
       "Deponere betekent neerleggen: de deponentia hebben hun actieve vormen als het ware neergelegd."),
    mk("Hoe vertaal je loquitur?", ["hij spreekt", "hij wordt gesproken", "hij sprak", "zij spreken"], 0,
       "Loquor, loqui is een deponens. De vorm is passief, de betekenis actief: hij spreekt."),
    tabel("Is het werkwoord een deponens?",
          [("hortatur", J), ("precatur", J), ("sequitur", J), ("curatur", F), ("amatur", F), ("datur", F)],
          "Curatur, amatur en datur zijn gewone passieve vormen: hij wordt verzorgd, bemind, gegeven. Hortari, precari en sequi bestaan niet in de actieve vorm."),
    mk("Hoe vertaal je Lucius pauperem conspicatur?", ["Lucius ziet de arme man.", "Lucius wordt gezien door de arme man.", "De arme man ziet Lucius.", "Lucius werd door de arme gezien."], 0,
       "Conspicari is een deponens: zien, opmerken. Pauperem is het lijdend voorwerp."),
    koppel("Koppel de imperatief aan de vertaling.",
           [["emite!", "koop! (meer personen)"], ["da!", "geef!"], ["abi!", "ga weg!"], ["sequere!", "volg!"], ["noli timere!", "vrees niet!"]],
           ["hij koopt"],
           "Hij koopt is geen imperatief maar een gewone vorm: emit."),
    sorteer("Imperatief enkelvoud of meervoud?", ["enkelvoud", "meervoud"],
            [["audi", "enkelvoud"], ["audite", "meervoud"], ["rege", "enkelvoud"], ["regite", "meervoud"], ["hortare", "enkelvoud"], ["hortamini", "meervoud"]],
            "Het meervoud krijgt -te of -ite, bij deponentia -mini."),
    keuze("De kooplui roepen Emite, in het [[*meervoud|enkelvoud|perfectum]], want ze spreken [[*alle mensen op de markt|één klant|zichzelf]] aan.",
          "Emite is de imperatief meervoud van emere. Davus spreekt de koopman aan met da, in het enkelvoud."),
    mk("Wat vraagt Davus aan de koopman?", ["om brood", "om geld", "om werk", "om fruit"], 0,
       "Da mihi panem, quaeso: geef me brood, alsjeblieft. Panem is accusatief van panis."),
    mk("Wat antwoordt de koopman?", ["Zonder geld krijg je geen brood.", "Neem maar wat je wil hebben.", "Kom morgen terug voor brood.", "Vraag het aan de rijke Lucius."], 0,
       "Sine pecunia panem non accipies: zonder geld zal je geen brood krijgen. Accipies is een futurum."),
    tabel("Klopt dit volgens de tekst?",
          [("Davus heeft geen geld.", J), ("Lucius betaalt het brood.", J), ("Davus volgt Lucius.", J),
           ("De koopman geeft Davus gratis brood.", F), ("Lucius stuurt Davus weg.", F), ("Davus is een rijke koopman.", F)],
          "De koopman stuurt Davus weg (abi). Lucius betaalt en zegt sequere me. Davus is een pauper."),
    mk("Wat bedoelt Lucius met Noli timere?", ["Wees niet bang.", "Je mag niet eten.", "Neem niets mee.", "Ga niet weg."], 0,
       "Noli + infinitief is een verbod: noli timere, vrees niet. Timere is vrezen."),
    mk("Hoe zeg je: luister, kinderen!", ["Audite, pueri!", "Audi, pueri!", "Audimus, pueri!", "Audiunt pueri!"], 0,
       "Meer kinderen: imperatief meervoud audite. Pueri is hier de vocatief meervoud."),
    sleep("Vul in: [[Sequere]] me, Dave! [[Emite]] poma, amici!",
          ["Sequitur", "Emit"],
          "Tegen één persoon: sequere (deponens). Tegen meer vrienden: emite (meervoud)."),
    mk("Wat betekent hortamini?", ["spoor aan! (tegen meer personen)", "jullie worden door iemand aangespoord", "wij sporen elkaar steeds aan", "hij spoort de anderen aan"], 0,
       "Bij een deponens is -mini zowel de imperatief meervoud als jullie sporen aan. Gewone werkwoorden hebben -mini alleen in het passief."),
    mk("Welke vorm is de imperatief enkelvoud van facere?", ["fac", "face", "facite", "facis"], 0,
       "Facere, dicere, ducere en ferre hebben een korte imperatief: fac, dic, duc, fer."),
    mk("Wat betekent Gratias tibi ago?", ["Ik dank je.", "Ik geef je geld.", "Ik ken je.", "Ik smeek je."], 0,
       "Gratias agere betekent bedanken. Tibi is datief: aan jou."),
    mk("Waarom hielp Lucius de arme man?", ["De tekst zegt het niet.", "Lucius is de broer van de arme Davus.", "De koopman verplicht Lucius om te betalen.", "Davus heeft vroeger voor Lucius gewerkt."], 0,
       "De tekst zegt alleen: Lucius pauperem conspicatur. Een goede lezer houdt zich aan wat er staat. Rijke Romeinen gaven soms voedsel of geld aan armen."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["pecunia", "pecuniair"], ["pauper", "pauper"], ["sequi", "sequentie"], ["loqui", "eloquent"]],
           ["brood"],
           "Brood is een Germaans woord. Van panis komt wel het Franse pain."),
    volgorde("Zet de gebeurtenissen in de juiste volgorde.",
             ["de kooplui prijzen hun waren aan", "Davus vraagt om brood", "de koopman stuurt hem weg", "Lucius ziet Davus en betaalt", "Davus volgt Lucius"],
             "Tum (dan) is het keerpunt: dan komt Lucius erbij."),
    open_("Wat leert dit tekstje over het verschil tussen arm en rijk in Rome?",
          "Arme mensen hadden soms niet eens geld voor brood, terwijl rijken veel bezaten. Op de markt kreeg je niets zonder te betalen. Soms hielpen rijken de armen, zoals Lucius. De staat deelde later ook graan uit aan arme burgers.",
          "Gebruik wat Davus, de koopman en Lucius zeggen."),
]
