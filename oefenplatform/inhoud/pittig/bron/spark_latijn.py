"""Pittige hoofdstukken bij Latijn ✨ Spark.

Iets extra van Connectopia, niet voor de Examencommissie (die heeft geen Latijn
in de 1ste graad). Eén pittig hoofdstuk per groep van vier gewone hoofdstukken
(spark/bron/latijn/s01-s20), telkens twintig vragen zoals bij de andere
Spark-vakken. Geen nieuwe leerstof: enkel wat in het leerplan Klassieke talen
1ste graad (Katholiek Onderwijs Vlaanderen, oktober 2024) en in de gewone
hoofdstukken staat. De verdieping zit in nieuwe zinnetjes en in vragen die
meer leerstof combineren. Kim, 29 november 2026: "doe maar".
"""
import importlib
from importlib.util import find_spec

NIVEAU = "spark"
VAK = "Latijn"
BESTAND = "spark-latijn-pittig.json"

THEMAS = [
    ("naamvallen", "Latijn lezen en de naamvallen"),
    ("werkwoorden", "Bijvoeglijke naamwoorden en werkwoordstijden"),
    ("verbuigingen", "Verbuigingen en voornaamwoorden"),
    ("passief", "Passief, deponentia, trappen en onregelmatige werkwoorden"),
    ("lezen", "Participium, AcI en teksten lezen"),
]

_PAK = f"{__package__ + '.' if __package__ else ''}spark_lat_themas"

HOOFDSTUKKEN = [
    (titel, importlib.import_module(f"{_PAK}.{naam}").VRAGEN)
    for naam, titel in THEMAS
    if find_spec(f"{_PAK}.{naam}")
]
