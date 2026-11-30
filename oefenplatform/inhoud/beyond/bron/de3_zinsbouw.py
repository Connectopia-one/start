# -*- coding: utf-8 -*-
"""Zinsbouw, zinsdelen, voegwoorden, voorzetsels, bijwoorden, telwoorden,
uitspraak en spelling.

Uit de grammaticalijst van de vakfiche Duits van de 3de graad doorstroom
(moderne talen):
  * soorten zinnen: mededelend, vragend, bevelend, uitroepend, ontkennend en
    bevestigend; enkelvoudige zinnen met de Satzklammer (Ich stehe um 6 Uhr
    auf); samengestelde zinnen met neven- en onderschikking (Ich komme nicht,
    denn ich habe keine Zeit / weil ich keine Zeit habe); zinsdelen;
  * voegwoorden: frequente nevenschikkende en onderschikkende;
  * voorzetsels: frequente, met een vaste naamval, Wechselpräpositionen en
    samengetrokken vormen; bijwoorden (immer, viel, nie); hoofd- en
    rangtelwoorden (3, am dritten);
  * uitspraak en spelling: klanken, klemtoon, de relatie tussen klank- en
    schriftbeeld en de spelling van woorden.

Deel 1: soorten zinnen, zinsdelen, Satzklammer en voegwoorden.
Deel 2: voorzetsels, bijwoorden, telwoorden, uitspraak en spelling.
"""
from de3_hulp import M, W, I

DEEL1 = [
    M("Welke soort zin is Was für ein schöner Tag!?",
      ["een uitroepende zin", "een vragende zin", "een bevelende zin", "een ontkennende zin"], 0,
      "Was für ein ...! drukt bewondering uit. Het uitroepteken helpt."),
    M("Welke zinnen zijn ontkennend? Duid alles aan wat klopt.",
      ["Ich habe keinen Hunger.", "Er kommt heute nicht.", "Sie hat Hunger.", "Kommt er heute?"], [0, 1],
      "Kein ontkent een zelfstandig naamwoord, nicht de rest van de zin."),
    I("Vul het ontkennende woord in: Ich habe ... Geschwister.", ["keine"],
      "Geschwister zonder lidwoord: keine Geschwister."),
    W("Op de vraag Hast du keine Zeit? antwoord je bevestigend met Doch!", True,
      "Op een ontkennende vraag zeg je doch om het tegendeel te bevestigen: Doch, ich habe Zeit."),
    M("Wat is in de zin Morgen fahren wir nach Hamburg de persoonsvorm?",
      ["fahren", "Morgen", "wir", "nach Hamburg"], 0,
      "In een Duitse hoofdzin staat de persoonsvorm altijd op de tweede plaats. Morgen staat vooraan, dus komt wir na fahren."),
    M("Wat is in de zin Ich schenke meiner Mutter Blumen het meewerkend voorwerp?",
      ["meiner Mutter", "Blumen", "Ich", "schenke"], 0,
      "Aan wie schenk ik? Aan mijn moeder: meewerkend voorwerp in de datief. Blumen is het lijdend voorwerp."),
    W("In Wir spielen am Samstag Fußball is am Samstag een bijwoordelijke bepaling van tijd.", True,
      "Wanneer? Am Samstag: een bijwoordelijke bepaling van tijd."),
    M("Welke zin heeft een correcte Satzklammer?",
      ["Ich rufe dich morgen an.", "Ich anrufe dich morgen.", "Ich rufe an dich morgen.", "Ich dich morgen anrufe."], 0,
      "Bij een scheidbaar werkwoord staat het voorvoegsel achteraan: rufe ... an."),
    I("Zet het werkwoord op de juiste plaats: Er ist gestern in Berlin ... (angekommen / ankommen). Schrijf het werkwoord.", ["angekommen"],
      "Perfekt: ist ... angekommen. Het voltooid deelwoord sluit de Satzklammer achteraan."),
    M("Vul aan: Ich komme nicht, ... ich keine Zeit habe.",
      ["weil", "denn", "aber", "und"], 0,
      "Habe staat achteraan, dus een onderschikkend voegwoord: weil."),
    M("Vul aan: Ich komme nicht, ... ich habe keine Zeit.",
      ["denn", "weil", "dass", "obwohl"], 0,
      "Denn is nevenschikkend: de woordvolgorde blijft die van een hoofdzin, habe staat op de tweede plaats."),
    M("Welke voegwoorden zijn onderschikkend en sturen de persoonsvorm naar het einde? Duid alles aan wat klopt.",
      ["dass", "wenn", "obwohl", "oder"], [0, 1, 2],
      "Dass, wenn en obwohl leiden een bijzin in. Oder is nevenschikkend, net als und, aber en denn."),
    I("Vul aan: Ich weiß nicht, ... er morgen kommt. (of)", ["ob"],
      "Ob: of, bij een indirecte ja-neevraag. Wenn betekent als of wanneer."),
    W("In de bijzin Ich glaube, dass er krank ist staat ist achteraan.", True,
      "Na dass staat de persoonsvorm aan het einde van de bijzin."),
    M("Vul aan: Nicht Paul, ... Lisa hat gewonnen.",
      ["sondern", "aber", "oder", "denn"], 0,
      "Nicht ..., sondern ...: niet ..., maar wel ... Na een ontkenning gebruik je sondern."),
    M("Wat gebeurt er met de woordvolgorde als de bijzin vooraan staat: Wenn es regnet, ... ?",
      ["bleiben wir zu Hause", "wir bleiben zu Hause", "wir zu Hause bleiben", "zu Hause wir bleiben"], 0,
      "De bijzin telt als eerste zinsdeel. De persoonsvorm van de hoofdzin komt meteen daarna: bleiben wir."),
    W("Na und verandert de woordvolgorde: Ich lese und mein Bruder spielt Gitarre is fout.", False,
      "Und is nevenschikkend: de woordvolgorde blijft gewoon. De zin is correct."),
    M("Welke zin is een bevelende zin?",
      ["Mach bitte das Licht aus!", "Machst du das Licht aus?", "Er macht das Licht aus.", "Das Licht ist aus."], 0,
      "Een Imperativ met het werkwoord vooraan: een bevel of een vraag om iets te doen."),
    I("Vul aan: Als ich klein ..., wohnten wir in Köln. (was, van sein)", ["war"],
      "Als + Präteritum voor één periode in het verleden. War staat in de bijzin achteraan."),
    W("Een vragende zin zonder vraagwoord begint met het onderwerp: Du kommst mit?", False,
      "Bij een ja-neevraag staat de persoonsvorm vooraan: Kommst du mit?"),
]

DEEL2 = [
    M("Vul aan: Ich lege das Buch auf ... Tisch. (waarheen?)",
      ["den", "dem", "der", "des"], 0,
      "Auf is een Wechselpräposition. Waarheen? accusatief: auf den Tisch."),
    M("Vul aan: Das Buch liegt auf ... Tisch. (waar?)",
      ["dem", "den", "der", "die"], 0,
      "Waar? datief: auf dem Tisch."),
    M("Welke voorzetsels nemen altijd de accusatief? Duid alles aan wat klopt.",
      ["für", "ohne", "durch", "mit"], [0, 1, 2],
      "Durch, für, gegen, ohne, um: altijd accusatief. Mit neemt de datief."),
    I("Schrijf de samengetrokken vorm van in das.", ["ins"],
      "In das wordt ins: Ich gehe ins Kino. Zo ook in dem = im, zu dem = zum, zu der = zur."),
    I("Vul aan met de samengetrokken vorm: Ich gehe ... Arzt. (zu dem)", ["zum"],
      "Zu dem wordt zum: zum Arzt."),
    W("Wegen neemt in geschreven taal de genitief: wegen des Regens.", True,
      "Wegen + genitief: door, wegens. In gesproken taal hoor je ook de datief."),
    M("Welke voorzetsels zijn Wechselpräpositionen? Duid alles aan wat klopt.",
      ["in", "an", "aus", "bei"], [0, 1],
      "In, an, auf, über, unter, vor, hinter, neben, zwischen: waar? datief, waarheen? accusatief. Aus en bei nemen altijd de datief."),
    M("Vul aan: Ich wohne seit drei Jahren ... Gent.",
      ["in", "nach", "zu", "bei"], 0,
      "Waar je woont: in + stad. Nach gebruik je voor een richting: nach Gent fahren."),
    W("Ich fahre zu Berlin is correct Duits.", False,
      "Naar een stad of land zonder lidwoord: nach. Ich fahre nach Berlin."),
    M("Wat betekent nie?",
      ["nooit", "nu", "nog", "niet"], 0,
      "Nie: nooit. Niet is nicht, nog is noch, nu is jetzt."),
    M("Welke bijwoorden zeggen hoe vaak iets gebeurt? Duid alles aan wat klopt.",
      ["immer", "oft", "manchmal", "dort"], [0, 1, 2],
      "Altijd, vaak, soms. Dort (daar) is een plaats."),
    I("Vul aan: Er ist am ... Mai geboren. (3de, rangtelwoord)", ["dritten", "3."],
      "Am dritten Mai: rangtelwoord met uitgang -en na am. Geschreven: am 3. Mai."),
    M("Hoe lees je 2. Stock?",
      ["zweiter Stock", "zwei Stock", "zweite Stocke", "zweiten Stöcke"], 0,
      "Een punt na een getal maakt er een rangtelwoord van: der zweite Stock, im zweiten Stock."),
    W("Alle zelfstandige naamwoorden schrijf je in het Duits met een hoofdletter.", True,
      "Das Haus, der Hund, die Freundschaft: altijd een hoofdletter."),
    M("Hoe spreek je ei uit in mein?",
      ["zoals aai in haai", "zoals ie in fiets", "zoals ee in been", "zoals ui in huis"], 0,
      "Ei klinkt als aai: mein, Eis. Ie klinkt als ie: Liebe. Dat verschil hoor je tussen Wein en Wien."),
    M("In welke woorden klinkt ch zoals in het Nederlandse woord lach? Duid alles aan wat klopt.",
      ["Buch", "machen", "ich", "Milch"], [0, 1],
      "Na a, o, u en au klinkt ch hard: Buch, machen. Na i, e, ä, ö, ü en l klinkt het zacht: ich, Milch."),
    I("Schrijf het woord met ß: de straat in het Duits (zonder lidwoord).", ["Straße"],
      "Na een lange klinker of tweeklank schrijf je ß: die Straße, groß, heißen."),
    W("In Duitsland schrijf je dass met ß: daß.", False,
      "Sinds de spellinghervorming schrijf je dass met ss, na een korte klinker."),
    M("Op welke lettergreep ligt de klemtoon in anrufen?",
      ["an", "ru", "fen", "op geen enkele"], 0,
      "Bij scheidbare werkwoorden ligt de klemtoon op het voorvoegsel: ANrufen, AUFstehen."),
    W("De Umlaut verandert de klank: schon (al) en schön (mooi) klinken anders.", True,
      "Ö klinkt als eu in neus. Schon en schön zijn twee verschillende woorden."),
]
