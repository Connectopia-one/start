# -*- coding: utf-8 -*-
"""Zet het eigen hoofdstuk van bedrijfseconomie (be_strategie.py) in
../bedrijfseconomie.json.

    python3 bron/bouw_bedrijfseconomie.py

🌍 Beyond doorstroom, vak bedrijfseconomie (economie-wiskunde), vakfiche
2027_bedrijfseconomie_3DO. Examen 120 minuten, digitaal, geen giscorrectie,
MAR en formularium erbij. Fiscaliteit en boekhouden 50 %, financieel beleid
30 %, strategische planning 20 %.

Alle leerdoelen van bedrijfseconomie staan ook in de vakfiche
bedrijfswetenschappen en recht. De veertien passende thema's (gewone en
pittige hoofdstukken, met hun bundels) worden daarom in de databank
gekopieerd uit dat vak; zie de SQL in /mnt/project-files/bedrijfseconomie/.
Alleen het belang van een bedrijfsstrategie en de actuele ontwikkelingen
zitten daar in het hoofdstuk over SWOT en stakeholders, dat niet bij
bedrijfseconomie hoort. Dat stuk krijgt hier een eigen hoofdstuk.
"""
import json, pathlib, sys
HIER = pathlib.Path(__file__).parent
sys.path.insert(0, str(HIER)); sys.path.insert(0, str(HIER.parents[1]))
import bouw_bedrijfswetenschappen as bw  # noqa: E402
import be_strategie as be  # noqa: E402

vragen = be.DEEL1
assert len(vragen) == 20
for i, v in enumerate(vragen, 1):
    bw.controleer(be.TITEL, i, v)
for m in bw.gokpatronen(be.TITEL, vragen):
    raise SystemExit(m)
h = [{"titel": be.TITEL, "niveau": "beyond-doorstroom", "gratis": False, "vragen": vragen}]
for m in bw.evenwicht_waar(h):
    raise SystemExit(m)
doel = HIER.parent / "bedrijfseconomie.json"
doel.write_text(json.dumps({"hoofdstukken": h}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("1 hoofdstuk, 20 vragen in", doel.name)
