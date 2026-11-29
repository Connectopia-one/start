"""Pittige hoofdstukken bij Latijn 🌍 Beyond doorstroom.

Eén hoofdstuk per groep teksten, telkens dertig vragen, in examenvorm. Eigen
vragen, enkel over de teksten, woorden en grammatica die in de gewone
hoofdstukken (beyond/bron/latijn/) staan. Kim op 29 november 2026: "doe nu
maar" (heel het vak Latijn Beyond, met pittig en uitdaging).
"""
import importlib
from importlib.util import find_spec

NIVEAU = "beyond-doorstroom"
VAK = "Latijn"
BESTAND = "beyond-do-latijn-pittig.json"
AANTAL = 30

THEMAS = [
    ("helden", "Helden: Vergilius, Augustus, Horatius en hun navolgers"),
    ("liefde_a", "Verboden liefde: Dido, Nisus en Euryalus, Plautus en Catullus"),
    ("liefde_b", "Verboden liefde: van Tacitus tot Janus Secundus"),
    ("terra_a", "Terra incognita: reizen en verre volken in de oudheid"),
    ("terra_b", "Terra incognita: van Merlijn tot Cleynaerts"),
    ("dood_a", "Leven en dood: Vergilius, Cicero, Seneca en Martialis"),
    ("dood_b", "Leven en dood: van Augustinus tot Vesalius"),
]

_PAK = f"{__package__ + '.' if __package__ else ''}beyond_lat_themas"

HOOFDSTUKKEN = [
    (titel, importlib.import_module(f"{_PAK}.{naam}").VRAGEN)
    for naam, titel in THEMAS
    if find_spec(f"{_PAK}.{naam}")
]
