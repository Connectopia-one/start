# -*- coding: utf-8 -*-
"""Franse leer- en oefenbundels bij de extra hoofdstukken voor moderne talen.

Ze staan apart omdat ze dezelfde titel hebben als de Engelse bundels in
maak_moderne_talen.py (zie daar voor uitleg en bronnen). Elke pdf komt in de
map van zijn eigen vak.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from maak_moderne_talen import BUNDELS_FR_BOOST, BUNDELS_FR_BEYOND, FR_BOOST, FR_BEYOND, oefen

W = "190px"

BUNDELS = {FR_BOOST: BUNDELS_FR_BOOST, FR_BEYOND: BUNDELS_FR_BEYOND}

OEFENBUNDELS = {
    "oefenbundel-" + FR_BOOST: oefen(BUNDELS_FR_BOOST, [
        dict(kop="Genres", opdracht="", oefeningen=[
            ("rij", [("un sonnet", "poëzie, 14 verzen"), ("un haïku", "poëzie, 3 korte regels"), ("une tragédie", "drama, loopt slecht af"),
                     ("une comédie", "drama, doet lachen"), ("une fable", "proza, dieren en een moraal"), ("un roman policier", "proza, een detective")],
             "Welk hoofdgenre, en wat weet je erover?", "210px"),
            ("waar", "Un article d'opinion is fictie.", False),
            ("waar", "Une bande dessinée analyseer je met dezelfde begrippen als een roman.", True),
        ]),
        dict(kop="Bouwstenen", opdracht="Geef het Franse woord.", oefeningen=[
            ("rij", [("de verteller", "le narrateur"), ("tijd en ruimte", "le cadre"), ("een onverwachte wending", "un rebondissement"),
                     ("het hoofdpersonage", "le personnage principal"), ("een strofe", "une strophe"), ("een versregel", "un vers")], "", W),
            ("rij", [("« Je suis entrée dans la classe ... »", "ik-verteller"), ("« Léa regardait la maison. »", "zij-verteller")], "Welke verteller?", W),
            ("waar", "Le narrateur is altijd de auteur.", False),
        ]),
        dict(kop="Stijlfiguren", opdracht="Welke stijlfiguur? Geef de Franse naam.", oefeningen=[
            ("rij", [("Ma mère est un soleil.", "la métaphore"), ("Il est fort comme un lion.", "la comparaison"),
                     ("La ville dort sous la neige.", "la personnification"), ("J'ai attendu mille ans !", "l'hyperbole"),
                     ("Il nous a quittés.", "l'euphémisme"),
                     ("Pour qui sont ces serpents qui sifflent sur vos têtes ?", "l'allitération")], "", W),
        ]),
        dict(kop="Rijm en zinsdelen", opdracht="", oefeningen=[
            ("rij", [("aabb", "rimes plates"), ("abab", "rimes croisées"), ("abba", "rimes embrassées")], "Hoe heet het rijm in het Frans?", W),
            ("rij", [("Marie lit <u>un livre</u>.", "le COD"), ("Il parle <u>à sa mère</u>.", "le COI"), ("Elle est <u>contente</u>.", "l'attribut du sujet"),
                     ("<u>Demain</u>, nous partons.", "le complément circonstanciel"), ("<u>Mon frère</u> joue au foot.", "le sujet")],
             "Welk zinsdeel is onderstreept?", "210px"),
            ("kort", "Wat zijn <em>Ouf ! Aïe ! Hélas !</em>?", "des interjections (tussenwerpsels)", "170px"),
        ]),
    ]),
    "oefenbundel-" + FR_BEYOND: oefen(BUNDELS_FR_BEYOND, [
        dict(kop="Genres", opdracht="Welk genre?", oefeningen=[
            ("rij", [("fictie in een echte periode", "le roman historique"), ("wetenschap in de toekomst", "la science-fiction"),
                     ("live gebracht, met ritme en klank", "le slam"), ("tekst op een beat", "le rap"),
                     ("gezongen, met strofen en refrein", "la chanson"), ("een speurder zoekt een dader", "le roman policier")], "", "210px"),
            ("waar", "Liedteksten, slam en rap zijn ook literaire teksten.", True),
        ]),
        dict(kop="Personages en vertellers", opdracht="", oefeningen=[
            ("waar", "L'antagoniste kan ook de samenleving zijn.", True),
            ("waar", "Une critique mag je nooit tegenspreken.", False),
            ("kort", "« Il pensait qu'elle ne viendrait plus. » Welke verteller?", "een personele verteller", "170px"),
            ("kort", "« Des années plus tard, il comprendrait enfin. » Wat is dat?", "un flashforward (vooruitblik)", "170px"),
            ("open", "Wat bedoelen we met plusieurs niveaux de lecture?", "Gelaagdheid: de tekst heeft meer dan één betekenislaag, zoals een fabel die ook over macht bij mensen gaat.", 2),
        ]),
        dict(kop="Stijlfiguren", opdracht="Welke stijlfiguur? Geef de Franse naam.", oefeningen=[
            ("rij", [("Il faut lire. Il faut rêver. Il faut vivre.", "l'anaphore"), ("boire un verre", "la métonymie"),
                     ("Plus je cours, moins j'avance.", "le paradoxe"), ("Qui n'a jamais rêvé de voler ?", "la question rhétorique"),
                     ("Le temps passe, le thym reste.", "le jeu de mots"), ("Il s'est éteint paisiblement.", "l'euphémisme"),
                     ("Le vent hurlait.", "la personnification"), ("Elle a une volonté de fer.", "la métaphore")], "", W),
        ]),
        dict(kop="Rijm", opdracht="", oefeningen=[
            ("kort", "« La nuit, la pluie luit sur la rue. » Welk rijm?", "une rime intérieure", "170px"),
            ("rij", [("aabb", "rimes plates"), ("abab", "rimes croisées"), ("abba", "rimes embrassées")], "Hoe heet het rijm?", W),
            ("kort", "Hoe heet het als de zin doorloopt naar het volgende vers?", "un enjambement", "150px"),
        ]),
    ]),
}
