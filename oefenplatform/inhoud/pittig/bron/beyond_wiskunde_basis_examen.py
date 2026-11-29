"""Examentraining bij wiskunde basis 🌍 Beyond doorstroom.

Eén extra hoofdstuk van dertig vragen in de vormen van het examen wiskunde
3de graad doorstroom (analyse en statistiek). Kim op 29 november 2026, na
notities van een examen dat iemand online deelde. Apart importbestand, zodat
de bestaande pittige hoofdstukken niet opnieuw ingeladen moeten worden.
Grafieken: maak_prenten_wiskunde_basis_beyond.py.
"""
import importlib

NIVEAU = "beyond-doorstroom"
VAK = "Wiskunde basis"
BESTAND = "beyond-wiskunde-basis-examentraining.json"
AANTAL = 30

THEMAS = [
    ("examentraining", "Examentraining analyse en statistiek"),
]

HOOFDSTUKKEN = [
    (titel, importlib.import_module(f"{__package__ + '.' if __package__ else ''}beyond_wiskunde_basis_themas.{naam}").VRAGEN)
    for naam, titel in THEMAS
]
