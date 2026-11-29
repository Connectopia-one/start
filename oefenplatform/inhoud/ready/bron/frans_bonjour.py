# -*- coding: utf-8 -*-
"""Ready Frans (eerste kennismaking): Bonjour! Groeten en jezelf voorstellen.

Kim 29/11/2026: een kleine, speelse kennismaking met Frans voor het 3de en 4de
leerjaar, voor kinderen die er zin in hebben. Frans hoort pas vanaf het 5de
leerjaar bij de leerstof. Daarom alleen de eerste woordjes, veel prenten en
geen grammatica."""
from vr import mk, inv, wn
from frans_pad import P, L, uniek



TITEL = "Bonjour! Groeten en jezelf voorstellen"
UITLEG_1 = "Goeiedag en tot ziens zeggen in het Frans."
UITLEG_2 = "Zeggen hoe je heet, hoe oud je bent en hoe het gaat."

DEEL_1 = [
    mk("Twee kinderen zien elkaar 's morgens. Wat zeggen ze in het Frans?", ["Bonjour !", "Au revoir !", "Merci !", "Bonne nuit !"], 0, "Bonjour betekent goeiedag. Je zegt het als je iemand ziet.", prent=P("hallo")),
    mk("Wat betekent 'bonjour'?", ["goeiedag", "tot ziens", "dankjewel", "slaapwel"], 0, "Bon is goed, jour is dag: bonjour is goeiedag."),
    mk("Het kind gaat naar huis en wuift. Wat zegt het?", ["Au revoir !", "Bonjour !", "S'il te plaît !", "Pardon !"], 0, "Au revoir betekent tot ziens. Je zegt het als je weggaat.", prent=P("dag-zwaaien")),
    wn("'Salut' is een vriendelijk woordje om hallo te zeggen tegen een vriend.", True, "Salut is hallo, of ook dag. Tegen een vriend of vriendin mag dat."),
    mk("Wat betekent 'merci'?", ["dankjewel", "alsjeblieft", "goeiedag", "sorry"], 0, "Merci is dankjewel. Merci beaucoup is heel erg bedankt."),
    inv("Typ het Franse woord voor dankjewel.", "merci", "Merci betekent dankjewel."),
    mk("Hoe zeg je 'alsjeblieft' als je iets vraagt aan een vriend?", ["s'il te plaît", "merci", "au revoir", "bonsoir"], 0, "S'il te plaît is alsjeblieft. Aan een volwassene zeg je s'il vous plaît."),
    wn("'Bonne nuit' zeg je 's morgens als je wakker wordt.", False, "Bonne nuit betekent slaapwel. Dat zeg je 's avonds als je gaat slapen."),
    mk("Het is avond en je gaat slapen. Wat zeg je?", ["Bonne nuit !", "Bonjour !", "Merci !", "Salut !"], 0, "Bonne nuit is slaapwel. Nuit betekent nacht.", prent=L("lichaam-slapen")),
    mk("Wat betekent 'oui'?", ["ja", "nee", "misschien", "dank je"], 0, "Oui is ja. Non is nee."),
    mk("Wat betekent 'non'?", ["nee", "ja", "goed", "dag"], 0, "Non is nee. Het lijkt op het Engelse no."),
    inv("Typ in het Frans: tot ziens. (twee woorden)", "au revoir", "Au revoir betekent tot ziens."),
    wn("Tegen de juf zeg je 'Bonjour Madame'.", True, "Tegen een vrouw die je met u aanspreekt, zeg je Madame. Tegen een man zeg je Monsieur."),
    mk("Hoe zeg je goeiedag tegen de meester?", ["Bonjour Monsieur !", "Bonjour Madame !", "Salut mon ami !", "Bonne nuit Monsieur !"], 0, "Monsieur is meneer. Madame is mevrouw."),
    mk("Je botst per ongeluk tegen iemand. Wat zeg je?", ["Pardon !", "Merci !", "Bonjour !", "Oui !"], 0, "Pardon betekent sorry of excuseer."),
    wn("'Bonsoir' zeg je 's avonds als je iemand ziet.", True, "Bonsoir is goedenavond. Soir betekent avond."),
    mk("Welk woord betekent 'hallo' tegen een vriend?", ["salut", "merci", "pardon", "non"], 0, "Salut gebruik je tegen vrienden en familie."),
    inv("Typ het Franse woord voor ja.", "oui", "Oui betekent ja. Je zegt het als 'wie'."),
    mk("Wat zeg je als je iets krijgt?", ["Merci !", "Pardon !", "Bonne nuit !", "Au revoir !"], 0, "Als je iets krijgt, zeg je merci: dankjewel."),
    wn("'Au revoir' betekent goeiedag.", False, "Au revoir betekent tot ziens. Goeiedag is bonjour."),
    mk("De kinderen komen 's morgens in de klas. Wat zegt de juf?", ["Bonjour les enfants !", "Bonne nuit les enfants !", "Au revoir les enfants !", "Pardon les enfants !"], 0, "Les enfants betekent de kinderen. 's Morgens zeg je bonjour.", prent=P("juf")),
    mk("Wat betekent 'Madame'?", ["mevrouw", "meneer", "mama", "meisje"], 0, "Madame is mevrouw. Monsieur is meneer."),
    inv("Typ het Franse woord voor goeiedag.", "bonjour", "Bonjour: bon is goed, jour is dag."),
    wn("Je zegt 'merci' als iemand je helpt.", True, "Merci is dankjewel."),
]

DEEL_2 = [
    mk("Het kind stelt zich voor. Hoe zegt het 'ik heet Lisa'?", ["Je m'appelle Lisa.", "J'ai Lisa ans.", "Au revoir Lisa.", "Merci Lisa."], 0, "Je m'appelle betekent ik heet.", prent=P("voorstellen")),
    mk("Wat betekent 'Je m'appelle Tom'?", ["Ik heet Tom.", "Ik ben moe.", "Dag Tom.", "Ik heb een hond."], 0, "Je m'appelle is ik heet. Daarna volgt je naam."),
    mk("Hoe vraag je 'hoe heet jij?'", ["Comment tu t'appelles ?", "Ça va ?", "Tu as quel âge ?", "Où es-tu ?"], 0, "Comment betekent hoe. Comment tu t'appelles? is hoe heet jij?"),
    inv("Vul het ontbrekende woord in: Je m'___ Sara. (ik heet Sara)", "appelle", "Je m'appelle Sara: ik heet Sara."),
    mk("Het is je verjaardag en je wordt 9. Wat zeg je?", ["J'ai neuf ans.", "Je suis neuf.", "J'ai neuf chats.", "Je m'appelle neuf."], 0, "In het Frans heb je je leeftijd: j'ai neuf ans, ik heb negen jaar.", prent=L("samen-verjaardag")),
    mk("Wat betekent 'Tu as quel âge ?'", ["Hoe oud ben jij?", "Hoe heet jij?", "Hoe gaat het?", "Waar woon jij?"], 0, "Âge is leeftijd. Tu as quel âge? vraagt hoe oud je bent."),
    wn("In het Frans zeg je 'ik heb acht jaar': j'ai huit ans.", True, "Het Frans gebruikt hebben voor je leeftijd: j'ai huit ans."),
    mk("Wat betekent 'Ça va ?'", ["Hoe gaat het?", "Hoe heet je?", "Waar ga je naartoe?", "Hoe laat is het?"], 0, "Ça va? betekent hoe gaat het?"),
    mk("Het kind lacht en steekt de duim op. Wat zegt het?", ["Ça va bien !", "Ça ne va pas.", "Au revoir.", "Pardon."], 0, "Ça va bien: het gaat goed.", prent=P("blij")),
    mk("Het kind is verdrietig. Wat zegt het?", ["Ça ne va pas.", "Ça va très bien !", "Merci beaucoup !", "Bonjour !"], 0, "Ça ne va pas: het gaat niet goed. Ne … pas maakt iets ontkennend.", prent=P("verdrietig")),
    wn("'Ça va bien' betekent 'het gaat goed'.", True, "Bien is goed. Ça va bien: het gaat goed."),
    inv("Vul het ontbrekende woord in: Ça ___ ? (hoe gaat het?)", "va", "Ça va? betekent hoe gaat het?"),
    mk("Wat betekent 'Et toi ?'", ["En jij?", "Dag jij!", "Ben jij moe?", "Waar ben jij?"], 0, "Et is en, toi is jij. Na je antwoord vraag je: et toi?"),
    wn("'Je m'appelle' betekent 'ik ben moe'.", False, "Je m'appelle betekent ik heet."),
    mk("Kies het juiste gesprekje.", ["— Ça va ? — Oui, ça va bien, merci !", "— Ça va ? — Je m'appelle neuf.", "— Ça va ? — Au revoir les enfants.", "— Ça va ? — J'ai un chat ans."], 0, "Op ça va? antwoord je bijvoorbeeld oui, ça va bien, merci!"),
    mk("Hoe zeg je 'ik ben een jongen'?", ["Je suis un garçon.", "Je suis une fille.", "J'ai un garçon.", "Je m'appelle garçon."], 0, "Un garçon is een jongen, une fille is een meisje."),
    mk("Wat betekent 'une fille'?", ["een meisje", "een jongen", "een juf", "een vriend"], 0, "Une fille is een meisje. Un garçon is een jongen."),
    inv("Vul het ontbrekende woord in: J'ai dix ___. (ik ben tien jaar)", "ans", "Ans betekent jaar: j'ai dix ans."),
    wn("'Un garçon' is een meisje.", False, "Un garçon is een jongen. Une fille is een meisje."),
    mk("Hoe zeg je 'ik woon in Hasselt'?", ["J'habite à Hasselt.", "Je m'appelle Hasselt.", "J'ai Hasselt ans.", "Ça va Hasselt."], 0, "J'habite betekent ik woon."),
    mk("Hoe zeg je 'mijn vriend' over een jongen?", ["mon ami", "mon chat", "ma maison", "mon livre"], 0, "Un ami is een vriend. Une amie is een vriendin."),
    inv("Vul het ontbrekende woord in: Et ___ ? (en jij?)", "toi", "Et toi? betekent en jij?"),
    wn("'Ça ne va pas' zeg je als je je niet zo goed voelt.", True, "Ça ne va pas: het gaat niet goed."),
    mk("Wat past bij 'Enchanté' als je iemand voor het eerst ziet?", ["Aangenaam, leuk je te leren kennen.", "Ik ben heel moe vandaag.", "Ik ga nu naar huis.", "Ik heb honger."], 0, "Enchanté zeg je als je iemand voor het eerst ontmoet: aangenaam."),
]

uniek(DEEL_1, DEEL_2)
