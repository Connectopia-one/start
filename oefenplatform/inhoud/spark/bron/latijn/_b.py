# -*- coding: utf-8 -*-
"""Hulp voor Latijn Spark (1ste en 2de middelbaar).

Dit vak is iets extra van Connectopia: de Examencommissie heeft geen Latijn in
de 1ste graad. De leerstof volgt het openbare leerplan "Basisoptie Klassieke
talen", 1ste graad A-stroom, van Katholiek Onderwijs Vlaanderen (oktober 2024,
D/2024/13.758/354). Wat daar niet in staat (conjunctivus, plusquamperfectum,
gerundium, bijwoordelijke bijzinnen) komt hier niet aan bod.
De Latijnse tekstjes zijn eigen teksten van Connectopia, eenvoudig gehouden.
"""
import sys, re, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from uitdaging.bron._ex import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_  # noqa: F401

LEERPLAN = ("Leerplan Basisoptie Klassieke talen, 1ste graad A-stroom, Katholiek Onderwijs Vlaanderen (oktober 2024).")
EIGEN = "Eigen Latijnse tekst van Connectopia, geschreven bij het l" + LEERPLAN[1:]


def ster(tekst, woorden):
    for w in woorden:
        pat = r'(?<![\w*])' + re.escape(w["woord"]) + r'(?![\w*])'
        tekst, n = re.subn(pat, '*' + w["woord"] + '*', tekst, count=1)
        if n == 0:
            raise SystemExit("woord niet gevonden: " + w["woord"])
    return tekst


def Wl(*paren):
    return [{"woord": a, "uitleg": b} for a, b in paren]
