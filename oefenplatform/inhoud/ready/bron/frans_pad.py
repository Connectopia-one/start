# -*- coding: utf-8 -*-
"""Paden naar de prenten voor Frans in Ready (eerste kennismaking, 29/11/2026).
P: Kims nieuwe prenten (fr-*), L: prenten die al bij Launchpad staan,
T: telgroepjes die frans_prent.py zelf maakt."""


def P(n):
    return f"/examenvormen/ready/fr-{n}.webp"


def L(n):
    return f"/examenvormen/launchpad/{n}.webp"


def T(voorwerp, n):
    return f"/examenvormen/ready/fr-tel-{voorwerp}-{n}.webp"


def zonder(woord, lidw):
    """Het kind mag het woord typen met of zonder lidwoord."""
    return [woord, f"{lidw} {woord}" if not lidw.endswith("'") else f"{lidw}{woord}"]


VARIANTEN = ["Hoe zeg je dit in het Frans?", "Welk Frans woord past bij de prent?",
             "Kies het Franse woord voor wat je ziet.", "Hoe noem je dit in het Frans?",
             "Wat zie je op de prent? Kies in het Frans.", "Welk woord hoort bij de prent?",
             "Kijk naar de prent. Wat is het in het Frans?", "Hoe heet dit in het Frans?",
             "Wat staat er op de prent?", "Zoek het juiste Franse woord bij de prent.",
             "Welke naam past bij de prent?", "Kies de juiste Franse naam."]


def uniek(*delen):
    """Prentvragen met dezelfde zin ('Wat is dit?') krijgen elk een andere zin,
    zodat er geen twee gelijke vragen in een hoofdstuk staan. We schrijven het
    juiste antwoord altijd eerst; hier zetten we de opties vast door elkaar
    (ook in de bundels staat het juiste antwoord dan niet altijd bovenaan)."""
    import random
    gezien, i = set(), 0
    for deel in delen:
        for v in deel:
            if v["type"] == "meerkeuze" and v["antwoord"] == 0:
                r = random.Random(v["vraag"] + v["opties"][0])
                juist = v["opties"][0]; r.shuffle(v["opties"]); v["antwoord"] = v["opties"].index(juist)
            while v["vraag"].lower() in gezien:
                v["vraag"] = VARIANTEN[i]; i += 1
            gezien.add(v["vraag"].lower())
    return delen
