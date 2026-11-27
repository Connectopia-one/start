"""Hangt de beelden uit koppeling.json aan bestaande vragen.

De bouwscripts van de vakken roepen voeg_beelden_toe() aan vlak voor ze hun
importbestand schrijven. Zo blijft een beeld aan zijn vraag hangen, ook als
het vak later opnieuw gebouwd wordt. Zie bron/maak.py.
"""
import json
import pathlib

KOPPELING = pathlib.Path(__file__).parent / "koppeling.json"


def voeg_beelden_toe(bestand: str, hoofdstukken: list) -> int:
    """bestand zoals in koppeling.json, bv. "boost-doorstroom/chemie.json"."""
    if not KOPPELING.exists():
        return 0
    per_titel = json.loads(KOPPELING.read_text(encoding="utf-8")).get(bestand, {})
    aantal = 0
    for h in hoofdstukken:
        for nr, pad in per_titel.get(h["titel"], {}).items():
            vraag = h["vragen"][int(nr)]
            if vraag.get("afbeelding_url") not in (None, pad):
                raise SystemExit(f"{h['titel']}, vraag {int(nr) + 1} heeft al een ander beeld")
            vraag["afbeelding_url"] = pad
            aantal += 1
    return aantal
