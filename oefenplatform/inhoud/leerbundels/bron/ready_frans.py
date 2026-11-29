# -*- coding: utf-8 -*-
"""Leer- en oefenbundels bij Frans in Ready (3de en 4de leerjaar): een vroege,
speelse kennismaking voor kinderen die het graag willen (Kim 29/11/2026).
De vragen op het scherm staan in ../../ready/bron/frans_*.py.
De leerbundel is vooral een prentenwoordenboek: prent, Frans woord, Nederlands.

    python3 ready_frans.py              # alles
    python3 ready_frans.py school       # één hoofdstuk
"""
import sys
from ready_gemeen import met_prenten, maak, prent_html, READY

HOE = ["Schrijf met potlood, dan kan je gerust iets uitgommen.",
       "Lees elke opdracht eerst helemaal voor je begint. Vraag gerust hulp aan een volwassene.",
       "Het antwoordblad zit achteraan. Scheur het eraf voor je begint."]
B = "150px"
ON = "{aantal} oefeningen op papier, met een antwoordblad achteraan."
VAK = "Frans"
INTRO = ("Dit is een vroege, speelse kennismaking met Frans, voor wie het graag wil. "
         "In het 3de en 4de leerjaar staat er normaal nog geen Frans op het programma. Niets moet, alles mag.")


def P(n): return f"/examenvormen/ready/fr-{n}.webp"
def L(n): return f"/examenvormen/launchpad/{n}.webp"


def kaarten(items, per=4):
    """Prentenwoordenboek: prent, Frans woord (vet) en Nederlands eronder."""
    cel = []
    for pad, fr, nl in items:
        cel.append(f'<div style="flex:0 0 calc({100 // per}% - 8px);border:1px solid #e4ded0;border-radius:12px;padding:6px;'
                   f'text-align:center;break-inside:avoid">{prent_html(pad, "30mm")}'
                   f'<div style="font-weight:800;font-size:14pt">{fr}</div><div style="color:#6b7260">{nl}</div></div>')
    return ("p", '<div style="display:flex;flex-wrap:wrap;gap:8px">' + "".join(cel) + "</div>")


def kort_prenten(oefen, max_aantal=8):
    """met_prenten zet alle prentvragen in de oefenbundel; voor Frans houden we het bij 8."""
    r = oefen["reeksen"][-1]
    if r["kop"] == "Kijk goed naar de prent":
        r["oefeningen"] = r["oefeningen"][:max_aantal]


H = {}

H["bonjour"] = ("frans-bonjour-ready", "frans", dict(
    vak=VAK, niveau=READY, titel="Bonjour! Groeten en jezelf voorstellen",
    onder="Goeiedag en tot ziens zeggen, en vertellen hoe je heet, hoe oud je bent en hoe het gaat.",
    secties=[
        dict(kop="Voor wie is dit?", blokken=[("p", INTRO)]),
        dict(kop="Groeten", blokken=[kaarten([(P("hallo"), "Bonjour !", "goeiedag"), (P("dag-zwaaien"), "Au revoir !", "tot ziens"),
                                               (L("lichaam-slapen"), "Bonne nuit !", "slaapwel"), (P("juf"), "Bonjour Madame !", "goeiedag mevrouw")]),
            ("fig", '<table style="width:100%"><tr><th>Frans</th><th>Nederlands</th></tr>'
                    '<tr><td>salut</td><td>hallo (tegen een vriend)</td></tr><tr><td>bonsoir</td><td>goedenavond</td></tr>'
                    '<tr><td>merci</td><td>dankjewel</td></tr><tr><td>s\'il te plaît</td><td>alsjeblieft</td></tr>'
                    '<tr><td>pardon</td><td>sorry</td></tr><tr><td>oui / non</td><td>ja / nee</td></tr>'
                    '<tr><td>Madame / Monsieur</td><td>mevrouw / meneer</td></tr></table>')]),
        dict(kop="Jezelf voorstellen", blokken=[kaarten([(P("voorstellen"), "Je m'appelle Lisa.", "Ik heet Lisa."), (L("samen-verjaardag"), "J'ai neuf ans.", "Ik ben negen jaar."),
                                                          (P("blij"), "Ça va bien !", "Het gaat goed!"), (P("verdrietig"), "Ça ne va pas.", "Het gaat niet goed.")]),
            ("kader", "— Bonjour ! Comment tu t'appelles ?<br>— Je m'appelle Tom. Et toi ?<br>— Je m'appelle Lisa. Ça va ?<br>— Oui, ça va bien, merci !"),
            ("weetje", "In het Frans heb je je leeftijd: j'ai neuf ans betekent letterlijk ik heb negen jaar.")]),
    ],
    onthoud=["Bonjour = goeiedag, au revoir = tot ziens.", "Je m'appelle … = ik heet …", "J'ai … ans = ik ben … jaar.", "Ça va ? = hoe gaat het?"]),
    dict(vak=VAK, niveau=READY, titel="Bonjour! Groeten en jezelf voorstellen", onder=ON, hoe=HOE, reeksen=[
        dict(kop="Wat betekent het?", oefeningen=[("rij", [("bonjour", "goeiedag"), ("au revoir", "tot ziens"), ("merci", "dankjewel"), ("bonne nuit", "slaapwel"), ("oui", "ja"), ("non", "nee")], "Schrijf het Nederlandse woord.", B)]),
        dict(kop="Waar of niet waar?", oefeningen=[("waar", "'Salut' zeg je tegen een vriend.", True), ("waar", "'Au revoir' zeg je als je iemand ziet aankomen.", False),
            ("waar", "'Merci' betekent dankjewel.", True), ("waar", "'Ça va ?' betekent hoe heet je?", False)]),
        dict(kop="Stel jezelf voor", oefeningen=[("open", "Vul aan met je eigen naam: Je m'appelle …", "Je m'appelle (eigen naam).", 1),
            ("open", "Vul aan met je eigen leeftijd: J'ai … ans.", "J'ai huit ans. / J'ai neuf ans.", 1),
            ("open", "Hoe gaat het met jou? Schrijf: Ça va bien. of Ça ne va pas.", "eigen antwoord", 1)]),
        dict(kop="Teken", oefeningen=[("teken", "Teken jezelf en schrijf er een wolkje bij: Bonjour ! Je m'appelle …", "eigen tekening", 55)]),
    ]))

TEL = [("1", "un"), ("2", "deux"), ("3", "trois"), ("4", "quatre"), ("5", "cinq"), ("6", "six"), ("7", "sept"), ("8", "huit"), ("9", "neuf"), ("10", "dix"),
       ("11", "onze"), ("12", "douze"), ("13", "treize"), ("14", "quatorze"), ("15", "quinze"), ("16", "seize"), ("17", "dix-sept"), ("18", "dix-huit"), ("19", "dix-neuf"), ("20", "vingt")]


def teltabel(van, tot):
    rijen = "".join(f'<tr><td style="text-align:center;font-weight:800">{c}</td><td>{w}</td></tr>' for c, w in TEL[van - 1:tot])
    return f'<table style="width:60%"><tr><th>Getal</th><th>In het Frans</th></tr>{rijen}</table>'


H["tellen"] = ("frans-tellen-ready", "frans", dict(
    vak=VAK, niveau=READY, titel="Un, deux, trois! Tellen tot 20",
    onder="De getallen van 1 tot 20 in het Frans, met groepjes om te tellen.",
    secties=[
        dict(kop="Voor wie is dit?", blokken=[("p", INTRO)]),
        dict(kop="Van 1 tot 10", blokken=[("fig", teltabel(1, 10)), ("weetje", "Bij sept (7) hoor je de p niet: je zegt 'set'. Neuf (9) betekent ook nieuw.")]),
        dict(kop="Van 11 tot 20", blokken=[("fig", teltabel(11, 20)),
            ("kader", "Vanaf 17 plak je twee getallen aan elkaar:<br>dix-sept = 10 + 7 &nbsp;·&nbsp; dix-huit = 10 + 8 &nbsp;·&nbsp; dix-neuf = 10 + 9")]),
        dict(kop="Tel mee", blokken=[kaarten([("/examenvormen/ready/fr-tel-potloden-3.webp", "trois", "3"), ("/examenvormen/ready/fr-tel-gommen-5.webp", "cinq", "5"),
                                               (L("tot20-ballonnen-7"), "sept", "7"), (L("tot20-eendjes-12"), "douze", "12")])]),
    ],
    onthoud=["un, deux, trois, quatre, cinq", "six, sept, huit, neuf, dix", "onze, douze, treize, quatorze, quinze, seize", "dix-sept, dix-huit, dix-neuf, vingt"]),
    dict(vak=VAK, niveau=READY, titel="Un, deux, trois! Tellen tot 20", onder=ON, hoe=HOE, reeksen=[
        dict(kop="Schrijf het getal", oefeningen=[("rij", [("trois", "3"), ("huit", "8"), ("dix", "10"), ("douze", "12"), ("quinze", "15"), ("vingt", "20")], "Schrijf het getal in cijfers.", "70px")]),
        dict(kop="Schrijf in het Frans", oefeningen=[("rij", [("2", "deux"), ("5", "cinq"), ("7", "sept"), ("11", "onze"), ("16", "seize"), ("19", "dix-neuf")], "Schrijf het Franse woord.", B)]),
        dict(kop="Tel verder", oefeningen=[("open", "un, deux, trois, … (schrijf de volgende drie)", "quatre, cinq, six", 1),
            ("open", "onze, douze, treize, … (schrijf de volgende drie)", "quatorze, quinze, seize", 1)]),
        dict(kop="Waar of niet waar?", oefeningen=[("waar", "Dix-huit is 18.", True), ("waar", "Quatre is 14.", False), ("waar", "Vingt is 20.", True)]),
    ]))

H["school"] = ("frans-school-ready", "frans", dict(
    vak=VAK, niveau=READY, titel="À l'école: woorden op school",
    onder="De school, de klas, de juf, de meester en de leerling, en wat er in je boekentas zit.",
    secties=[
        dict(kop="Voor wie is dit?", blokken=[("p", INTRO)]),
        dict(kop="Op school", blokken=[kaarten([(L("verkeer-school"), "l'école", "de school"), (P("klas"), "la classe", "de klas"),
                                                 (P("bibliotheek"), "la bibliothèque", "de bibliotheek"), (P("schoolbord"), "le tableau", "het bord"),
                                                 (P("juf"), "la maîtresse", "de juf"), (P("meester"), "le maître", "de meester"),
                                                 (P("voorstellen"), "l'élève", "de leerling"), (P("stoel"), "la chaise", "de stoel")])]),
        dict(kop="In mijn boekentas", blokken=[kaarten([(P("boekentas"), "le cartable", "de boekentas"), (P("pennenzak"), "la trousse", "de pennenzak"),
                                                         (P("potlood"), "le crayon", "het potlood"), (P("balpen"), "le stylo", "de balpen"),
                                                         (P("gom"), "la gomme", "de gom"), (P("lat"), "la règle", "de lat"),
                                                         (P("schaar"), "les ciseaux", "de schaar"), (P("lijmstift"), "la colle", "de lijm"),
                                                         (P("schrift"), "le cahier", "het schrift"), (L("vormen-boek"), "le livre", "het boek")])]),
        dict(kop="Le, la of l'?", blokken=[("p", "Voor een Frans woord staat <strong>le</strong>, <strong>la</strong> of <strong>l'</strong>. Dat is zoals de of het. Leer het woordje er meteen bij: le crayon, la gomme, l'école.")]),
    ],
    onthoud=["l'école, la classe, la bibliothèque", "la maîtresse, le maître, l'élève", "le crayon, le stylo, la gomme, la règle", "le cartable, la trousse, le cahier"]),
    dict(vak=VAK, niveau=READY, titel="À l'école: woorden op school", onder=ON, hoe=HOE, reeksen=[
        dict(kop="Wat betekent het?", oefeningen=[("rij", [("l'école", "de school"), ("la maîtresse", "de juf"), ("l'élève", "de leerling"), ("la bibliothèque", "de bibliotheek"), ("la chaise", "de stoel")], "Schrijf het Nederlandse woord.", B)]),
        dict(kop="In het Frans", oefeningen=[("rij", [("het potlood", "le crayon"), ("de gom", "la gomme"), ("de lat", "la règle"), ("de schaar", "les ciseaux"), ("de boekentas", "le cartable")], "Schrijf het Franse woord met le, la of les.", B)]),
        dict(kop="Waar of niet waar?", oefeningen=[("waar", "'Le maître' is de meester.", True), ("waar", "'La trousse' is een boekentas.", False), ("waar", "'Le cahier' is een schrift.", True)]),
        dict(kop="Teken je pennenzak", oefeningen=[("teken", "Teken wat er in jouw pennenzak zit. Schrijf bij elk ding het Franse woord.", "eigen tekening, bv. le crayon, la gomme, le stylo", 60)]),
    ]))

H["thuis"] = ("frans-thuis-ready", "frans", dict(
    vak=VAK, niveau=READY, titel="À la maison: woorden thuis",
    onder="Het huis, de kamers en de meubels, dieren, spelen en je familie.",
    secties=[
        dict(kop="Voor wie is dit?", blokken=[("p", INTRO)]),
        dict(kop="In huis", blokken=[kaarten([(L("lezen-huis"), "la maison", "het huis"), (L("vormen-deur"), "la porte", "de deur"),
                                               (P("raam"), "la fenêtre", "het raam"), (P("bed"), "le lit", "het bed"),
                                               (P("tafel"), "la table", "de tafel"), (P("lamp"), "la lampe", "de lamp"),
                                               (L("verhaal-koken"), "la cuisine", "de keuken")]),
            ("p", "La chambre is de slaapkamer: daar staat le lit.")]),
        dict(kop="Dieren, spelen en familie", blokken=[kaarten([(L("klank-kat"), "le chat", "de kat"), (L("lezen-hond-slaapt"), "le chien", "de hond"),
                                                                 (L("verkeer-fietser"), "le vélo", "de fiets"), (L("lezen-bal"), "la balle", "de bal"),
                                                                 (L("samen-gezin"), "la famille", "het gezin")]),
            ("fig", '<table style="width:70%"><tr><th>Frans</th><th>Nederlands</th></tr><tr><td>maman</td><td>mama</td></tr><tr><td>papa</td><td>papa</td></tr>'
                    '<tr><td>le frère</td><td>de broer</td></tr><tr><td>la sœur</td><td>de zus</td></tr></table>'),
            ("kader", "J'ai un chat. = Ik heb een kat.<br>J'ai un frère. = Ik heb een broer.")]),
    ],
    onthoud=["la maison, la porte, la fenêtre", "le lit, la table, la lampe, la cuisine", "le chat, le chien, le vélo, la balle", "maman, papa, le frère, la sœur"]),
    dict(vak=VAK, niveau=READY, titel="À la maison: woorden thuis", onder=ON, hoe=HOE, reeksen=[
        dict(kop="Wat betekent het?", oefeningen=[("rij", [("la maison", "het huis"), ("la porte", "de deur"), ("la fenêtre", "het raam"), ("le lit", "het bed"), ("le chien", "de hond")], "Schrijf het Nederlandse woord.", B)]),
        dict(kop="In het Frans", oefeningen=[("rij", [("de kat", "le chat"), ("de tafel", "la table"), ("de fiets", "le vélo"), ("de zus", "la sœur")], "Schrijf het Franse woord met le of la.", B)]),
        dict(kop="Waar of niet waar?", oefeningen=[("waar", "'La cuisine' is de keuken.", True), ("waar", "'Le frère' is de zus.", False), ("waar", "'La lampe' is de lamp.", True)]),
        dict(kop="Mijn huis", oefeningen=[("teken", "Teken je eigen kamer. Schrijf er de Franse woorden bij die je kent: le lit, la lampe, la fenêtre, …", "eigen tekening", 60),
            ("open", "Heb je een huisdier, een broer of een zus? Schrijf: J'ai un chat. / J'ai un frère. / …", "eigen antwoord", 1)]),
    ]))

H["dag"] = ("frans-dag-ready", "frans", dict(
    vak=VAK, niveau=READY, titel="À table et ma journée: aan tafel en mijn dag",
    onder="Mes, vork, lepel, bord en glas, lekker of vies, en wat je doet op een dag.",
    secties=[
        dict(kop="Voor wie is dit?", blokken=[("p", INTRO)]),
        dict(kop="Aan tafel", blokken=[kaarten([(L("klank-mes"), "le couteau", "het mes"), (P("vork"), "la fourchette", "de vork"),
                                                 (P("lepel"), "la cuillère", "de lepel"), (P("bord"), "l'assiette", "het bord"),
                                                 (L("vormen-glas"), "le verre", "het glas"), (P("ontbijt"), "le petit-déjeuner", "het ontbijt")]),
            ("weetje", "Voor het eten zeg je: Bon appétit ! Dat is smakelijk!")]),
        dict(kop="Lekker, vies of geweldig?", blokken=[kaarten([(P("lekker"), "C'est bon !", "Het is lekker!"), (P("vies"), "Beurk !", "Bah, vies!"),
                                                                 (P("juichen"), "Super ! Génial !", "Geweldig!")], per=3)]),
        dict(kop="Mijn dag", blokken=[kaarten([(P("opstaan"), "Je me lève.", "Ik sta op."), (L("lichaam-tanden"), "Je me brosse les dents.", "Ik poets mijn tanden."),
                                                (P("lekker"), "Je mange.", "Ik eet."), (L("verkeer-school"), "Je vais à l'école.", "Ik ga naar school."),
                                                (L("lichaam-slapen"), "Je dors.", "Ik slaap.")]),
            ("fig", '<table style="width:70%"><tr><th>Frans</th><th>Nederlands</th></tr><tr><td>le matin</td><td>de ochtend</td></tr>'
                    '<tr><td>le soir</td><td>de avond</td></tr><tr><td>J\'ai faim.</td><td>Ik heb honger.</td></tr><tr><td>Je suis fatigué.</td><td>Ik ben moe.</td></tr></table>')]),
    ],
    onthoud=["le couteau, la fourchette, la cuillère", "l'assiette, le verre", "C'est bon ! Beurk ! Super !", "Je me lève, je mange, je dors."]),
    dict(vak=VAK, niveau=READY, titel="À table et ma journée: aan tafel en mijn dag", onder=ON, hoe=HOE, reeksen=[
        dict(kop="Wat betekent het?", oefeningen=[("rij", [("le couteau", "het mes"), ("la fourchette", "de vork"), ("la cuillère", "de lepel"), ("l'assiette", "het bord"), ("le verre", "het glas")], "Schrijf het Nederlandse woord.", B)]),
        dict(kop="Lekker of vies?", oefeningen=[("rij", [("Je vindt frietjes lekker.", "C'est bon !"), ("Je vindt spruitjes vies.", "Beurk !"), ("Je krijgt een cadeautje.", "Super !")], "Wat zeg je in het Frans?", B)]),
        dict(kop="Mijn dag", oefeningen=[("open", "Zet in de goede volgorde: je dors – je me lève – je mange – je vais à l'école", "je me lève – je mange – je vais à l'école – je dors", 2)]),
        dict(kop="Waar of niet waar?", oefeningen=[("waar", "'Je dors' betekent ik slaap.", True), ("waar", "'Le matin' is de avond.", False), ("waar", "'Bon appétit !' betekent smakelijk.", True)]),
        dict(kop="Teken", oefeningen=[("teken", "Teken je ontbijt op een bord. Schrijf de Franse woorden erbij die je kent: l'assiette, le verre, la cuillère, …", "eigen tekening", 55)]),
    ]))


if __name__ == "__main__":
    for k in sys.argv[1:] or list(H):
        naam, vakmap, leer, oefen = H[k]
        met_prenten(leer, oefen, "frans_" + k)
        # Het prentenwoordenboek is al de 'kijk en leer' van deze bundels.
        leer["secties"] = [s for s in leer["secties"] if s["kop"] != "Kijk en leer"]
        kort_prenten(oefen)
        maak(naam, vakmap, leer, oefen)
