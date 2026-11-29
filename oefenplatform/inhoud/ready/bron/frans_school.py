# -*- coding: utf-8 -*-
"""Ready Frans (eerste kennismaking): op school (Kim 29/11/2026: school,
bibliotheek, leerling, leerkracht en wat er in de boekentas zit)."""
from vr import mk, inv, wn
from frans_pad import P, L, zonder, uniek

TITEL = "À l'école: woorden op school"
UITLEG_1 = "De school, de klas, de juf, de meester en de leerling."
UITLEG_2 = "Wat zit er in je boekentas en je pennenzak?"

DEEL_1 = [
    mk("Het kind gaat naar school. Hoe zeg je school in het Frans?", ["l'école", "la maison", "la classe", "le parc"], 0, "L'école is de school.", prent=L("verkeer-school")),
    mk("Wat zie je hier?", ["la classe", "la cuisine", "la bibliothèque", "le jardin"], 0, "Dit is een klas: la classe.", prent=P("klas")),
    mk("Waar ben je hier?", ["la bibliothèque", "la classe", "la cuisine", "la boulangerie"], 0, "Een plek met veel boeken is la bibliothèque, de bibliotheek.", prent=P("bibliotheek")),
    mk("Wie is dit?", ["la maîtresse", "le maître", "l'élève", "la directrice"], 0, "De juf is la maîtresse.", prent=P("juf")),
    mk("Wie is dit?", ["le maître", "la maîtresse", "l'élève", "le papa"], 0, "De meester is le maître.", prent=P("meester")),
    mk("Wat betekent 'l'élève'?", ["de leerling", "de leerkracht", "de klas", "de school"], 0, "L'élève is de leerling: het kind dat leert."),
    wn("'La maîtresse' is de juf.", True, "La maîtresse is de juf. Le maître is de meester."),
    wn("'Le maître' is de directeur.", False, "Le maître is de meester."),
    mk("Wat zie je hier?", ["le tableau", "la table", "la fenêtre", "le livre"], 0, "Het bord in de klas is le tableau.", prent=P("schoolbord")),
    mk("Wat is dit?", ["la chaise", "la table", "le lit", "la porte"], 0, "Een stoel is la chaise.", prent=P("stoel")),
    mk("Wat is dit?", ["le livre", "le lit", "la lampe", "le cahier"], 0, "Een boek is le livre.", prent=L("vormen-boek")),
    wn("'La bibliothèque' is de plek met veel boeken.", True, "In la bibliothèque leen je boeken."),
    inv("Typ het Franse woord voor boek.", zonder("livre", "le"), "Een boek is le livre."),
    inv("Typ het Franse woord voor stoel.", zonder("chaise", "la"), "Een stoel is la chaise."),
    mk("Wat betekent 'la classe'?", ["de klas", "de kast", "de keuken", "de tas"], 0, "La classe is de klas."),
    mk("Wat betekent 'l'école'?", ["de school", "de klas", "de juf", "de bibliotheek"], 0, "L'école is de school."),
    wn("'Le tableau' is het bord in de klas.", True, "Op le tableau schrijft de juf."),
    wn("'La chaise' is een tafel.", False, "La chaise is een stoel. Een tafel is la table."),
    mk("De juf zegt: 'Ouvrez vos livres !' Wat moet je doen?", ["Je boek openen.", "Je stoel pakken.", "Naar buiten gaan.", "Je jas aandoen."], 0, "Ouvrez betekent doe open, vos livres is jullie boeken."),
    mk("De juf zegt: 'Silence, s'il vous plaît !' Wat bedoelt ze?", ["Stil zijn, alsjeblieft.", "Zingen, alsjeblieft.", "Hard roepen, alsjeblieft.", "Eten, alsjeblieft."], 0, "Silence betekent stilte."),
    mk("Welk woord hoort NIET bij school?", ["le lit", "le tableau", "l'élève", "la classe"], 0, "Le lit is een bed. Dat staat thuis, niet op school."),
    wn("Een jongen die leert is 'un élève'. Een meisje dat leert is 'une élève'.", True, "Élève is voor jongens en meisjes hetzelfde woord."),
    inv("Typ het Franse woord voor klas.", zonder("classe", "la"), "De klas is la classe."),
    mk("Waar leen je boeken op school?", ["la bibliothèque", "le tableau", "la chaise", "la cour de récréation"], 0, "Boeken leen je in la bibliothèque. La cour de récréation is de speelplaats."),
]

DEEL_2 = [
    mk("Wat is dit?", ["le crayon", "le stylo", "la gomme", "la règle"], 0, "Een potlood is le crayon.", prent=P("potlood")),
    mk("Wat is dit?", ["la gomme", "la colle", "le cahier", "la trousse"], 0, "Een gom is la gomme.", prent=P("gom")),
    mk("Wat is dit?", ["le cahier", "le livre", "la trousse", "le cartable"], 0, "Een schrift is le cahier.", prent=P("schrift")),
    mk("Wat is dit?", ["la trousse", "la gomme", "le cartable", "la colle"], 0, "Een pennenzak is la trousse.", prent=P("pennenzak")),
    mk("Wat is dit?", ["le cartable", "la trousse", "la chaise", "la bibliothèque"], 0, "Een boekentas is le cartable.", prent=P("boekentas")),
    mk("Wat is dit?", ["la règle", "le crayon", "la colle", "le stylo"], 0, "Een lat is la règle.", prent=P("lat")),
    mk("Wat is dit?", ["les ciseaux", "les crayons", "la colle", "le cartable"], 0, "Een schaar is les ciseaux. In het Frans zeg je het altijd als meervoud.", prent=P("schaar")),
    mk("Wat is dit?", ["le stylo", "le crayon", "la règle", "la trousse"], 0, "Een balpen is le stylo.", prent=P("balpen")),
    mk("Wat is dit?", ["la colle", "la gomme", "le stylo", "la règle"], 0, "Een lijmstift is la colle (of le bâton de colle).", prent=P("lijmstift")),
    wn("'Le crayon' is een potlood.", True, "Le crayon is een potlood."),
    wn("'La gomme' is een lijmstift.", False, "La gomme is een gom. Lijm is la colle."),
    wn("'Le cartable' is je boekentas.", True, "Le cartable is de boekentas."),
    wn("'Les ciseaux' is een lat.", False, "Les ciseaux is een schaar. Een lat is la règle."),
    inv("Typ het Franse woord voor gom.", zonder("gomme", "la"), "Een gom is la gomme."),
    inv("Typ het Franse woord voor schrift.", zonder("cahier", "le"), "Een schrift is le cahier."),
    inv("Typ het Franse woord voor balpen.", zonder("stylo", "le"), "Een balpen is le stylo."),
    mk("Wat stop je in 'la trousse'?", ["je potloden", "je fiets", "je boterhammen", "je jas"], 0, "La trousse is de pennenzak: daar zitten je potloden in."),
    mk("Waarmee trek je een rechte lijn?", ["la règle", "la colle", "la gomme", "le cahier"], 0, "Met la règle, de lat, trek je een rechte lijn."),
    mk("Waarmee plak je papier vast?", ["la colle", "les ciseaux", "la règle", "le stylo"], 0, "Met la colle, de lijm, plak je."),
    mk("Waarmee knip je?", ["les ciseaux", "la gomme", "le crayon", "le cartable"], 0, "Met les ciseaux, de schaar, knip je."),
    mk("Waarmee gom je een foutje uit?", ["la gomme", "la colle", "le stylo", "la règle"], 0, "Met la gomme gom je uit."),
    mk("Welk woord hoort NIET in de pennenzak?", ["la chaise", "le crayon", "la gomme", "le stylo"], 0, "La chaise is een stoel. Die past niet in je pennenzak!"),
    wn("'Le stylo' is een balpen.", True, "Le stylo is een balpen."),
    inv("Typ het Franse woord voor potlood.", zonder("crayon", "le"), "Een potlood is le crayon."),
]

uniek(DEEL_1, DEEL_2)
