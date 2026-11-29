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
    tekst = pad.read_text(encoding="utf-8")
    data = json.loads(tekst)
    # Zelfde opmaak houden als het bestand al had (inspringen, slotregel).
    tweede = tekst.split("\n")[1] if "\n" in tekst else "  "
    inspring = len(tweede) - len(tweede.lstrip(" ")) or 2
    n = voeg_beelden_toe(bestand, data["hoofdstukken"])
    slot = "\n" if tekst.endswith("\n") else ""
    pad.write_text(json.dumps(data, ensure_ascii=False, indent=inspring) + slot, encoding="utf-8")
    print(f"{bestand}: {n} vragen met een beeld")
