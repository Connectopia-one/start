"""Koppel een beeld aan een vraag op basis van het begin van de vraagtekst.

    kv = koppelaar("beyond/statistiek.json", KOPPELING)
    kv("Een menu heeft vier voorgerechten", "menu-4-6")

Stopt met een fout als er geen of meer dan één vraag zo begint, zodat een
verbouwde vraag nooit stil een verkeerd beeld krijgt.
"""
import json
from pathlib import Path


def koppelaar(best, koppeling, ander=False):
    hoofd = json.loads((Path(__file__).resolve().parents[2] / best).read_text(encoding="utf-8"))["hoofdstukken"]

    def kv(begin, naam, deel=None, mag_ontbreken=False):
        hits = [(h["titel"], i) for h in hoofd for i, v in enumerate(h["vragen"])
                if v["vraag"].startswith(begin) and (deel is None or h["titel"].endswith(f"deel {deel}"))]
        if not hits and mag_ontbreken:
            return
        if len(hits) != 1:
            raise SystemExit(f"{best}: {len(hits)} vragen voor: {begin}")
        koppeling.append((*hits[0], naam, best) if ander else (*hits[0], naam))
    return kv
