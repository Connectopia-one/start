"""Hangt de beelden uit koppeling.json rechtstreeks aan een importbestand.

Voor vakken zonder bouwscript dat het hele bestand opnieuw schrijft, zoals
spark/geschiedenis.json. Mag zo vaak draaien als je wil.

    python3 inhoud/beeldvragen/bron/zet_beelden.py spark/geschiedenis.json
"""
import json
import pathlib
import sys

INHOUD = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(INHOUD))
from beeldvragen.koppeling import voeg_beelden_toe  # noqa: E402

for bestand in sys.argv[1:]:
    pad = INHOUD / bestand
    data = json.loads(pad.read_text(encoding="utf-8"))
    n = voeg_beelden_toe(bestand, data["hoofdstukken"])
    pad.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{bestand}: {n} vragen met een beeld")
