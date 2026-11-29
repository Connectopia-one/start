# -*- coding: utf-8 -*-
"""Korte schrijfwijze voor de vragen van bedrijfseconomie en boekhouden en
commercieel project (🌍 Beyond dubbele finaliteit)."""


def M(vraag, opties, antwoord, uitleg):
    return dict(type="meerkeuze", vraag=vraag, opties=list(opties), antwoord=antwoord, uitleg=uitleg)


def W(vraag, antwoord, uitleg):
    return dict(type="waarofniet", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def I(vraag, antwoord, uitleg):
    return dict(type="invultekst", vraag=vraag, antwoord=antwoord, uitleg=uitleg)


def T(vraag, rijen, antwoord, uitleg, kolommen=None):
    v = dict(type="tabel", vraag=vraag, rijen=list(rijen), antwoord=list(antwoord), uitleg=uitleg)
    if kolommen:
        v["kolommen"] = list(kolommen)
    return v


def S(vraag, kolommen, items, uitleg):
    return dict(type="sorteren", vraag=vraag, kolommen=list(kolommen), items=[list(i) for i in items], uitleg=uitleg)


def K(vraag, paren, extra, uitleg):
    return dict(type="koppelen", vraag=vraag, paren=[list(p) for p in paren], extra=list(extra), uitleg=uitleg)


def KL(vraag, uitleg):
    return dict(type="keuzelijst", vraag=vraag, uitleg=uitleg)


def SZ(vraag, extra, uitleg):
    return dict(type="sleepzin", vraag=vraag, extra=list(extra), uitleg=uitleg)


def V(vraag, opties, uitleg):
    return dict(type="volgorde", vraag=vraag, opties=list(opties), uitleg=uitleg)


def O(vraag, antwoord):
    return dict(type="open", vraag=vraag, antwoord=antwoord)


def C(casus, vragen):
    return dict(casus=casus, vragen=list(vragen))
