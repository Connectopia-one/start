# -*- coding: utf-8 -*-
"""Zet de hoofdstukken in latijn/ samen in ../latijn.json.

    python3 bron/bouw_latijn.py

Beyond doorstroom, derde graad, Latijn (leerstof Examencommissie 3DO, 2027).
Elk hoofdstuk is één opgelegde tekst uit de bijlage van de Examencommissie
(bijlage3.txt, letterlijk overgenomen; FOUTEN in _b.py zet leesfouten recht).
De bestanden heten naar hun thema: h = Helden, v = Verboden liefde,
t = Terra incognita, l = Leven en dood, c = lectuur (eigen Nederlandse teksten
met bronnen), o = oefenen met een ongeziene tekst.

Bij meerkeuze worden de opties vast geschud (zaadje = de vraag).
"""
import importlib, random, sys, json, glob, os
HIER = os.path.dirname(os.path.abspath(__file__))
LAT = os.path.join(HIER, 'latijn'); sys.path.insert(0, LAT)
from _b import ster  # noqa: E402
ORDE = 'hvtlco'
mods = sorted((os.path.basename(f)[:-3] for f in glob.glob(LAT + '/[hvtlco][0-9][0-9]_*.py')), key=lambda m: (ORDE.index(m[0]), m))
H = []; prob = []; lang = tot = jj = ff = 0
for m in mods:
    M = importlib.import_module(m)
    lees = M.INLEIDING + ("\n\n" + ster(M.TEKST, M.WOORDEN) if M.TEKST else "")
    if getattr(M, 'NA', None): lees += "\n\n" + M.NA
    lees += "\n\nBron: " + M.BRON
    V = M.VRAGEN
    if len(V) != 20: prob.append(f"{m}: {len(V)} vragen")
    if 'fiche' in json.dumps(V, ensure_ascii=False).lower() + lees.lower(): prob.append(f"{m}: woord fiche")
    for i, v in enumerate(V):
        if v["type"] == "meerkeuze":
            r = random.Random(v["vraag"]); idx = list(range(len(v["opties"]))); r.shuffle(idx)
            juist = v["opties"][v["antwoord"]]; v["opties"] = [v["opties"][k] for k in idx]; v["antwoord"] = v["opties"].index(juist)
            tot += 1; L = [len(o) for o in v["opties"]]; a = v["antwoord"]
            if L[a] - max(L[:a] + L[a+1:]) > 3: lang += 1; prob.append(f"{m} vr{i+1} langste juist")
        if v["type"] == "tabel":
            for x in v["antwoord"]:
                jj += x is True; ff += x is False
    H.append({"titel": M.TITEL, "niveau": "beyond-doorstroom", "gratis": False, "leestekst": lees.strip(), "woordenlijst": M.WOORDEN, "vragen": V})
print(len(H), "hoofdstukken,", sum(len(h["vragen"]) for h in H), "vragen | meerkeuze", tot, "langste juist", lang, "| J", jj, "F", ff)
for p in prob: print(" !", p)
json.dump({"hoofdstukken": H}, open(os.path.join(HIER, '..', 'latijn.json'), 'w'), ensure_ascii=False, indent=1)
