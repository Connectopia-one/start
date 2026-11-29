# -*- coding: utf-8 -*-
"""Hulp voor Latijn Beyond: teksten uit de bijlage van de examencommissie (3DO, 2027)."""
import sys, re, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from uitdaging.bron._ex import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus
HIER = os.path.dirname(os.path.abspath(__file__))
_R = open(os.path.join(HIER, 'bijlage3.txt'), encoding='utf-8').read().split('\n')
KOP = 'Latijnse teksten bij de vakfiche Latijn 3 Doorstroomfinaliteit'
_KOPPEN = [i for i, l in enumerate(_R) if re.match(r'^(\(Thomas|[A-Z][A-Za-zë ]+(, |\s+Saturae|\s+Pro ))', l) and not l.startswith(' ') and len(l) < 120 and ',' in l]
BRONREGEL = "Latijnse tekst zoals in de bijlage bij de leerstof Latijn derde graad doorstroom van de Examencommissie secundair onderwijs (2027)."

FOUTEN = {'fedelibus': 'fidelibus', 'cur mortis adempta est.': 'cur mortis adempta est', 'quern nunc': 'quem nunc', 'vestutate': 'vetustate', 'ftigit': 'fugit', 'proimttunt': 'promittunt', 'cunae hie': 'cunae hic', 'permissirum': 'permissurum', 'longa site': 'longa siti', 'reus.:': 'reus.'}

def fix(t):
    for a, b in FOUTEN.items():
        t = t.replace(a, b)
    return t

def regels(kop):
    """Geeft de regels van het fragment met deze kop, zonder lege regels en paginakoppen."""
    i = next(k for k in _KOPPEN if _R[k].startswith(kop))
    j = next((k for k in _KOPPEN if k > i), len(_R))
    uit = []
    for l in _R[i + 1:j]:
        if KOP in l or not l.strip() or re.match(r'^\s*\d+\s*$', l):
            continue
        uit.append(l)
    return uit

def verzen(kop, start):
    """Poezie: lijst (nummer, vers). Versnummers in de marge worden weggehaald."""
    out = []; n = start
    for l in regels(kop):
        m = re.match(r'^(\d+)\s{2,}(.*)$', l.strip())
        t = fix(m.group(2) if m else l.strip())
        out.append((n, t)); n += 1
    return out

def proza(kop):
    """Proza: regels aan elkaar, afbrekingen hersteld."""
    t = ' '.join(re.sub(r'^\s*\d{1,3}\s{2,}', '', l).strip() for l in regels(kop))
    t = re.sub(r'(\w)- (\w)', r'\1\2', t)
    return fix(re.sub(r'\s+', ' ', t).strip())

def ster(tekst, woorden):
    for w in woorden:
        pat = r'(?<![\w*])' + re.escape(w["woord"]) + r'(?![\w*])'
        tekst, n = re.subn(pat, '*' + w["woord"] + '*', tekst, count=1)
        if n == 0:
            raise SystemExit("woord niet gevonden: " + w["woord"])
    return tekst

def Wl(*paren):
    return [{"woord": a, "uitleg": b} for a, b in paren]

def vers_tekst(vz, per=5):
    """Verzen in blokjes van 'per' met het versnummer vooraan."""
    out = []
    for i in range(0, len(vz), per):
        b = vz[i:i + per]
        out.append(f"({b[0][0]}) " + " / ".join(t for n, t in b))
    return "\n\n".join(out)

def drama(kop):
    """Toneeltekst: 'SPREKER: tekst' per beurt, scènetitels apart."""
    uit = []
    for l in regels(kop):
        l = re.sub(r'^\s*\d{1,3}\s+', '', l).strip()
        m = re.match(r'^([A-Z]{4,}):?\s+(.*)$', l)
        if l.startswith('Scaena'):
            uit.append('\n' + l + '\n')
        elif m:
            uit.append(m.group(1) + ': ' + m.group(2))
        else:
            uit[-1] += ' ' + l
    t = '\n'.join(uit)
    t = re.sub(r'(\w)- (\w)', r'\1\2', t)
    return fix(t.strip())
