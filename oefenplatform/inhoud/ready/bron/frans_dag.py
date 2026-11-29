# -*- coding: utf-8 -*-
"""Ready Frans (eerste kennismaking): aan tafel en mijn dag (Kim 29/11/2026: mes,
vork, lepel, bord, lekker, vies, geweldig, slapen, opstaan, tanden poetsen)."""
from vr import mk, inv, wn
from frans_pad import P, L, zonder, uniek

TITEL = "À table et ma journée: aan tafel en mijn dag"
UITLEG_1 = "Mes, vork, lepel en bord. Lekker, vies of geweldig?"
UITLEG_2 = "Opstaan, tanden poetsen, eten en slapen."

DEEL_1 = [
    mk("Wat is dit?", ["le couteau", "la fourchette", "la cuillère", "le verre"], 0, "Een mes is le couteau.", prent=L("klank-mes")),
    mk("Wat is dit?", ["la fourchette", "la cuillère", "le couteau", "la casserole"], 0, "Een vork is la fourchette.", prent=P("vork")),
    mk("Wat is dit?", ["la cuillère", "la fourchette", "le couteau", "le verre"], 0, "Een lepel is la cuillère.", prent=P("lepel")),
    mk("Wat is dit?", ["l'assiette", "la table", "le verre", "la fourchette"], 0, "Een bord om van te eten is l'assiette.", prent=P("bord")),
    mk("Wat is dit?", ["le verre", "le vélo", "la colle", "l'assiette"], 0, "Een glas is le verre.", prent=L("vormen-glas")),
    mk("Het kind vindt het eten heel lekker. Wat zegt het?", ["C'est bon !", "Beurk !", "Bonne nuit !", "Au revoir !"], 0, "C'est bon betekent het is lekker.", prent=P("lekker")),
    mk("Het kind vindt de spruitjes vies. Wat zegt het?", ["Beurk !", "C'est bon !", "Merci !", "Super !"], 0, "Beurk is bah of vies!", prent=P("vies")),
    mk("Het kind vindt iets geweldig. Wat roept het?", ["Super !", "Beurk !", "Pardon !", "Bonne nuit !"], 0, "Super of génial betekent geweldig.", prent=P("juichen")),
    mk("Wanneer eet je dit?", ["le petit-déjeuner", "le dîner", "le goûter", "le déjeuner"], 0, "Le petit-déjeuner is het ontbijt. Le déjeuner is het middageten en le dîner het avondeten.", prent=P("ontbijt")),
    wn("'Le couteau' is een mes.", True, "Le couteau is een mes."),
    wn("'La cuillère' is een vork.", False, "La cuillère is een lepel. Een vork is la fourchette."),
    wn("'Beurk !' zeg je als je iets vies vindt.", True, "Beurk is bah!"),
    wn("'C'est bon' betekent: het is vies.", False, "C'est bon betekent het is lekker."),
    inv("Vul het ontbrekende woord in: C'est ___ ! (het is lekker)", "bon", "C'est bon: het is lekker."),
    inv("Typ een Frans woord dat je roept als iets geweldig is.", ["super", "génial", "genial"], "Super en génial betekenen allebei geweldig."),
    mk("Waarmee eet je soep?", ["la cuillère", "le couteau", "la fourchette", "l'assiette"], 0, "Soep eet je met la cuillère, een lepel."),
    mk("Waarmee snij je je boterham?", ["le couteau", "la cuillère", "le verre", "l'assiette"], 0, "Met le couteau, het mes, snij je."),
    mk("Waaruit drink je?", ["le verre", "l'assiette", "la fourchette", "le couteau"], 0, "Je drinkt uit le verre, het glas."),
    mk("Wat betekent 'J'ai faim' ?", ["Ik heb honger.", "Ik heb dorst.", "Ik ben moe.", "Ik ben blij."], 0, "J'ai faim: ik heb honger."),
    mk("Wat betekent 'Bon appétit !' ?", ["Smakelijk!", "Slaapwel!", "Tot ziens!", "Gezondheid!"], 0, "Bon appétit zeg je voor het eten: smakelijk!"),
    mk("Je vindt de spruitjes niet lekker. Wat zeg je?", ["Beurk, je n'aime pas ça.", "C'est délicieux, merci beaucoup !", "Super, merci !", "Bonjour !"], 0, "Je n'aime pas ça: dat vind ik niet lekker."),
    mk("Wat zet je op tafel om van te eten?", ["l'assiette", "la chaise", "la lampe", "le lit"], 0, "Je eet van l'assiette, het bord."),
    wn("'Génial' en 'super' betekenen allebei geweldig.", True, "Génial en super: geweldig!"),
    inv("Typ het Franse woord voor glas.", zonder("verre", "le"), "Een glas is le verre."),
]

DEEL_2 = [
    mk("Wat doet het kind? Kies de goede zin.", ["Je me lève.", "Je dors.", "Je mange.", "Je vais à l'école."], 0, "Je me lève: ik sta op.", prent=P("opstaan")),
    mk("Wat doet het kind? Kies de goede zin.", ["Je me brosse les dents.", "Je me lave les mains.", "Je mange.", "Je dors."], 0, "Je me brosse les dents: ik poets mijn tanden.", prent=L("lichaam-tanden")),
    mk("Wat doet het kind?", ["Je dors.", "Je mange.", "Je joue.", "Je lis."], 0, "Je dors: ik slaap.", prent=L("lichaam-slapen")),
    mk("Wat doet het kind?", ["Je mange.", "Je dors.", "Je me lève.", "Je joue."], 0, "Je mange: ik eet.", prent=P("lekker")),
    mk("Waar gaat het kind naartoe?", ["Je vais à l'école.", "Je vais au lit.", "Je mange.", "Je vais à la bibliothèque."], 0, "Je vais à l'école: ik ga naar school.", prent=L("verkeer-school")),
    mk("Wat betekent 'je joue' ?", ["ik speel", "ik eet", "ik slaap", "ik lees"], 0, "Je joue: ik speel."),
    mk("Wat betekent 'dormir' ?", ["slapen", "opstaan", "eten", "spelen"], 0, "Dormir is slapen."),
    mk("Wat betekent 'manger' ?", ["eten", "drinken", "slapen", "lopen"], 0, "Manger is eten."),
    mk("Wat betekent 'se lever' ?", ["opstaan", "gaan slapen", "tanden poetsen", "eten"], 0, "Se lever is opstaan."),
    wn("'Je dors' betekent: ik slaap.", True, "Je dors: ik slaap."),
    wn("'Je mange' betekent: ik speel.", False, "Je mange betekent ik eet. Ik speel is je joue."),
    wn("'Se brosser les dents' is tanden poetsen.", True, "Les dents zijn de tanden."),
    wn("'Je me lève' zeg je 's avonds als je in bed kruipt.", False, "Je me lève is ik sta op. Dat doe je 's morgens."),
    mk("Wat doe je eerst 's morgens?", ["Je me lève.", "Je vais au lit.", "Je dis bonne nuit.", "Je dors."], 0, "'s Morgens sta je eerst op: je me lève."),
    mk("Wat zeg je 's avonds tegen mama?", ["Bonne nuit, maman !", "Bonjour, maman !", "Bon appétit, maman !", "Au revoir, maman !"], 0, "Bonne nuit is slaapwel."),
    mk("Wat betekent 'le matin' ?", ["de ochtend", "de avond", "de nacht", "de middag"], 0, "Le matin is de ochtend."),
    mk("Wat betekent 'le soir' ?", ["de avond", "de ochtend", "de nacht", "de middag"], 0, "Le soir is de avond. Bonsoir is goedenavond."),
    inv("Vul het ontbrekende woord in: Je ___ à l'école. (ik ga naar school)", "vais", "Je vais: ik ga."),
    inv("Typ het Franse woord voor slapen.", "dormir", "Slapen is dormir."),
    inv("Typ het Franse woord voor eten (iets opeten).", "manger", "Eten is manger."),
    mk("Wanneer eet je dit?", ["le matin", "le soir", "la nuit", "l'après-midi"], 0, "Het ontbijt eet je le matin, 's morgens.", prent=P("ontbijt")),
    mk("Hoe zeg je 'ik ben moe'?", ["Je suis fatigué.", "J'ai faim.", "Je suis content.", "Je me lève."], 0, "Je suis fatigué: ik ben moe. Een meisje schrijft fatiguée."),
    wn("'Le soir' is de avond.", True, "Le soir is de avond."),
    mk("Wat betekent 'Je suis content' ?", ["Ik ben blij.", "Ik ben moe.", "Ik ben boos.", "Ik heb honger."], 0, "Content betekent blij."),
]

uniek(DEEL_1, DEEL_2)
