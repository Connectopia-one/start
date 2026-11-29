"""Examentraining bij wiskunde 🌍 Beyond doorstroom (wiskunde gevorderd).

Twee extra hoofdstukken van dertig vragen in de vormen van het examen:
analyse, en statistiek, algebra en ruimte. Kim op 29 november 2026, na de
examentraining bij wiskunde basis (beyond_wiskunde_basis_examen.py). Apart
importbestand, zodat de bestaande pittige hoofdstukken blijven staan.
Grafieken: maak_prenten_wiskunde_beyond.py.
"""
import importlib

NIVEAU = "beyond-doorstroom"
VAK = "Wiskunde"
BESTAND = "beyond-wiskunde-examentraining.json"
AANTAL = 30

THEMAS = [
    ("examen_analyse", "Examentraining analyse"),
    ("examen_overig", "Examentraining statistiek, algebra en ruimte"),
]

_PAK = f"{__package__ + '.' if __package__ else ''}beyond_wiskunde_themas"
HOOFDSTUKKEN = [(titel, importlib.import_module(f"{_PAK}.{naam}").VRAGEN) for naam, titel in THEMAS]
