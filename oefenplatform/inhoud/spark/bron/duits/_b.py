# -*- coding: utf-8 -*-
"""Hulp voor Duits Spark (1ste en 2de middelbaar), een kennismaking.

Kim, 29 november 2026: een introductie Duits in Spark, als iets extra van
Connectopia. De Examencommissie heeft geen Duits in de 1ste graad; op school
begint Duits meestal pas in de 2de graad. Tien hoofdstukken op niveau A1, die
mooi aansluiten op Duits in Boost (2de graad, A2). Enkel schriftelijk: lezen,
woordenschat en de eerste grammatica.
De Duitse tekstjes zijn eigen teksten van Connectopia, eenvoudig gehouden.
"""
import sys, re, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from uitdaging.bron._ex import J, F, mk, inv, tabel, keuze, koppel  # noqa: F401

EIGEN = "Eigen Duitse tekst van Connectopia, geschreven voor een eerste kennismaking met Duits (niveau A1)."


def ster(tekst, woorden):
    for w in woorden:
        pat = r'(?<![\w*])' + re.escape(w["woord"]) + r'(?![\w*])'
        tekst, n = re.subn(pat, '*' + w["woord"] + '*', tekst, count=1)
        if n == 0:
            raise SystemExit("woord niet gevonden: " + w["woord"])
    return tekst


def Wl(*paren):
    return [{"woord": a, "uitleg": b} for a, b in paren]
