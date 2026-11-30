"""Pittige hoofdstukken bij Duits 🌍 Beyond doorstroom.

Eén hoofdstuk per thema, telkens dertig vragen, in examenvorm. Eigen vragen,
enkel wat in de gewone hoofdstukken (beyond/bron/de3_*.py) en de leerbundels
staat, en enkel schriftelijk: lezen, schrijven, woordenschat en grammatica.
Kim op 30 november 2026: Duits in Beyond, volledig zoals in Boost.
"""
import importlib
from importlib.util import find_spec

NIVEAU = "beyond-doorstroom"
VAK = "Duits"
BESTAND = "beyond-do-duits-pittig.json"
AANTAL = 30

THEMAS = [
    ("lezen", "Een Duitse tekst lezen: onderwerp, hoofdgedachte en hoofdpunten"),
    ("tekstsoorten", "Tekstsoorten, signaalwoorden en verwijswoorden"),
    ("kultur", "Cultuur van de Duitstalige landen en literaire teksten"),
    ("schrijven", "Schrijven en schriftelijke interactie"),
    ("mensch", "Woordvelden: personen, gevoelens en gezondheid"),
    ("alltag", "Woordvelden: wonen, eten, winkels, diensten en media"),
    ("welt", "Woordvelden: school, werk, vrije tijd, reizen en weer"),
    ("naamwoorden", "Naamwoorden, bijvoeglijke naamwoorden en naamvallen"),
    ("voornaamwoorden", "Voornaamwoorden: ook onbepaald en betrekkelijk"),
    ("tijden", "Präsens, Imperativ, Perfekt en Präteritum"),
    ("modi", "Futur, Konjunktiv II, Konjunktiv I en passief"),
    ("zinsbouw", "Zinsbouw, voegwoorden, voorzetsels en uitspraak"),
]

_PAK = f"{__package__ + '.' if __package__ else ''}beyond_de_themas"

HOOFDSTUKKEN = [
    (titel, importlib.import_module(f"{_PAK}.{naam}").VRAGEN)
    for naam, titel in THEMAS
    if find_spec(f"{_PAK}.{naam}")
]
