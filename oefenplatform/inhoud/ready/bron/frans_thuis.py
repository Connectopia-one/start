# -*- coding: utf-8 -*-
"""Ready Frans (eerste kennismaking): thuis (Kim 29/11/2026)."""
from vr import mk, inv, wn
from frans_pad import P, L, zonder, uniek

TITEL = "À la maison: woorden thuis"
UITLEG_1 = "Het huis, de deur, het raam, het bed en de keuken."
UITLEG_2 = "De kat, de hond, de fiets en je familie."

DEEL_1 = [
    mk("Wat zie je hier?", ["la maison", "la classe", "la porte", "la lampe"], 0, "Een huis is la maison.", prent=L("lezen-huis")),
    mk("Wat is dit?", ["la porte", "la table", "la fenêtre", "la maison"], 0, "Een deur is la porte.", prent=L("vormen-deur")),
    mk("Wat is dit?", ["la fenêtre", "la porte", "la lampe", "la bibliothèque"], 0, "Een raam is la fenêtre.", prent=P("raam")),
    mk("Wat is dit?", ["le lit", "le livre", "la table", "la lampe"], 0, "Een bed is le lit.", prent=P("bed")),
    mk("Wat is dit?", ["la table", "la chaise", "le lit", "la porte"], 0, "Een tafel is la table.", prent=P("tafel")),
    mk("Wat is dit?", ["la lampe", "la balle", "la table", "la porte"], 0, "Een lamp is la lampe.", prent=P("lamp")),
    mk("Mama kookt. In welke kamer is ze?", ["la cuisine", "la chambre", "la classe", "la salle de bain"], 0, "Koken doe je in la cuisine, de keuken.", prent=L("verhaal-koken")),
    wn("'La maison' is het huis.", True, "La maison is het huis."),
    wn("'La porte' is het raam.", False, "La porte is de deur. Het raam is la fenêtre."),
    wn("'Le lit' is het bed.", True, "Le lit is het bed."),
    wn("'La lampe' is de tafel.", False, "La lampe is de lamp. De tafel is la table."),
    inv("Typ het Franse woord voor huis.", zonder("maison", "la"), "Een huis is la maison."),
    inv("Typ het Franse woord voor bed.", zonder("lit", "le"), "Een bed is le lit. De t hoor je niet."),
    inv("Typ het Franse woord voor tafel.", zonder("table", "la"), "Een tafel is la table."),
    mk("Wat betekent 'la chambre'?", ["de slaapkamer", "de badkamer", "de woonkamer", "de keuken"], 0, "La chambre is de slaapkamer: daar staat je bed."),
    mk("Wat betekent 'la cuisine'?", ["de keuken", "de kelder", "de zolder", "de kast"], 0, "La cuisine is de keuken."),
    mk("Waar slaap je?", ["dans le lit", "sur la table", "sous la porte", "dans la lampe"], 0, "Je slaapt dans le lit: in het bed."),
    mk("Het is donker. Wat doe je aan?", ["la lampe", "la porte", "la table", "le lit"], 0, "Als het donker is, doe je la lampe aan."),
    mk("Wat betekent 'la fenêtre'?", ["het raam", "de deur", "het dak", "de muur"], 0, "La fenêtre is het raam."),
    wn("In het Frans staat er 'le' of 'la' voor een woord, zoals 'de' of 'het' in het Nederlands.", True, "Le en la betekenen de of het: le lit, la table."),
    mk("Kies het goede woordje: ___ maison", ["la", "le", "les", "du"], 0, "Het is la maison."),
    mk("Kies het goede woordje: ___ lit", ["le", "la", "les", "une"], 0, "Het is le lit."),
    wn("'La table' en het Nederlandse woord 'tafel' lijken op elkaar.", True, "Table en tafel lijken op elkaar. Zo kan je veel Franse woorden raden."),
    mk("Welk woord hoort NIET in huis?", ["l'école", "la cuisine", "la chambre", "la porte"], 0, "L'école is de school. Die is niet in je huis."),
]

DEEL_2 = [
    mk("Welk dier is dit?", ["le chat", "le chien", "la chaise", "le lit"], 0, "Een kat is le chat. De t hoor je niet.", prent=L("klank-kat")),
    mk("Welk dier is dit?", ["le chien", "le chat", "la chaise", "le cheval"], 0, "Een hond is le chien.", prent=L("lezen-hond-slaapt")),
    mk("Waarop rijdt het kind?", ["le vélo", "la voiture", "le bus", "le train"], 0, "Een fiets is le vélo.", prent=L("verkeer-fietser")),
    mk("Wat is dit?", ["la balle", "la lampe", "la table", "la colle"], 0, "Een bal is la balle. Een grote bal is le ballon.", prent=L("lezen-bal")),
    mk("Dit is een gezin. Hoe zeg je gezin in het Frans?", ["la famille", "la maison", "la classe", "la cuisine"], 0, "Een gezin is la famille.", prent=L("samen-gezin")),
    mk("Wat betekent 'maman'?", ["mama", "papa", "oma", "zus"], 0, "Maman is mama."),
    mk("Wat betekent 'papa'?", ["papa", "mama", "opa", "broer"], 0, "Papa is in het Frans ook papa."),
    mk("Wat betekent 'le frère'?", ["de broer", "de zus", "de vader", "de baby"], 0, "Le frère is de broer."),
    mk("Wat betekent 'la sœur'?", ["de zus", "de broer", "de moeder", "de oma"], 0, "La sœur is de zus."),
    wn("'Le chat' is de kat.", True, "Le chat is de kat."),
    wn("'Le chien' is de kip.", False, "Le chien is de hond."),
    wn("'Le vélo' is de fiets.", True, "Le vélo is de fiets."),
    wn("'La sœur' is de broer.", False, "La sœur is de zus. De broer is le frère."),
    inv("Typ het Franse woord voor kat.", zonder("chat", "le"), "Een kat is le chat."),
    inv("Typ het Franse woord voor hond.", zonder("chien", "le"), "Een hond is le chien."),
    inv("Typ het Franse woord voor mama.", "maman", "Mama is maman."),
    mk("Wat betekent 'J'ai un chat' ?", ["Ik heb een kat.", "Ik ben een kat.", "Ik zie een hond.", "Ik heb een fiets."], 0, "J'ai is ik heb: ik heb een kat."),
    mk("Wat betekent 'J'ai un frère' ?", ["Ik heb een broer.", "Ik heb een zus.", "Ik ben een broer.", "Ik heb een fiets."], 0, "Un frère is een broer."),
    mk("Hoe zeg je 'mijn hond'?", ["mon chien", "mon chat", "ma maison", "mon vélo"], 0, "Mon is mijn: mon chien."),
    mk("Hoe zeg je 'mijn mama'?", ["ma maman", "ma sœur", "mon frère", "mon chat"], 0, "Ma maman is mijn mama."),
    mk("Met welk ding speel je buiten?", ["la balle", "la lampe", "le lit", "la table"], 0, "Met la balle, de bal, speel je buiten."),
    wn("Een jong katje is in het Frans 'un chaton'.", True, "Un chaton is een kitten, een klein katje."),
    wn("'Le vélo' is een auto.", False, "Le vélo is een fiets. Een auto is la voiture."),
    mk("Hoe zeg je 'ik heb een hond'?", ["J'ai un chien.", "J'ai un chat.", "Je suis un chien.", "Je m'appelle chien."], 0, "J'ai un chien: ik heb een hond."),
]

uniek(DEEL_1, DEEL_2)
