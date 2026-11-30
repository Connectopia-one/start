# -*- coding: utf-8 -*-
"""Uitdaging Duits 🌍 Beyond doorstroom (30 november 2026), in de vormen van het
examen: 40 vragen die lezen, schrijven, cultuur, woordenschat en grammatica
door elkaar halen. Geen nieuwe leerstof: alles staat in de hoofdstukken van
Duits Beyond (zie ../../beyond/bron/de3_*.py). Enkel schriftelijk.
"""
from ._ex import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_

NIVEAU = "beyond-doorstroom"
VAK = "Duits"
BESTAND = "beyond-duits-uitdaging.json"
AANTAL = 40

ARTIKEL = ("Immer mehr Jugendliche in Deutschland machen nach dem Abitur ein freiwilliges soziales Jahr. Sie arbeiten zum Beispiel "
           "in einem Krankenhaus, in einem Kindergarten oder bei einem Sportverein. Dafür bekommen sie ein kleines Taschengeld. "
           "Viele sagen, dass sie in diesem Jahr selbstständiger geworden sind. Trotzdem gibt es auch Kritik: Das Taschengeld ist "
           "oft so niedrig, dass junge Leute ohne Hilfe der Eltern nicht davon leben können.")
BRIEF = ("Sehr geehrte Frau Hoffmann,\nvielen Dank für Ihre schnelle Antwort. Leider kann ich am 12. Juni nicht zum Vorstellungsgespräch kommen, "
         "weil ich an diesem Tag eine Prüfung habe. Wäre es möglich, das Gespräch auf den 14. Juni zu verschieben? "
         "Ich würde mich sehr freuen, Sie kennenzulernen.\nMit freundlichen Grüßen\nJonas Verhoeven")

VRAGEN = [
    # Lezen
    mk(f"{ARTIKEL}\n\nWat is het onderwerp van de tekst?",
       ["een vrijwillig sociaal jaar na de middelbare school", "hoe je je voorbereidt op het eindexamen Abitur", "werken in een ziekenhuis als verpleegster", "het zakgeld dat kinderen elke week van hun ouders krijgen om uit te geven"], 0,
       "Het hele artikel gaat over das freiwillige soziale Jahr na het Abitur."),
    tabel(f"{ARTIKEL}\n\nKlopt dit volgens het artikel?",
          [("De jongeren krijgen een klein zakgeld.", J), ("Ze werken enkel in ziekenhuizen.", F),
           ("Veel jongeren worden zelfstandiger.", J), ("Iedereen is tevreden over het zakgeld.", F)],
          "Zum Beispiel: ook in een kleuterschool of sportclub. Es gibt auch Kritik aan het lage zakgeld."),
    keuze(f"{ARTIKEL}\n\nHet woord Trotzdem kondigt [[*een tegenstelling|een voorbeeld|een besluit]] aan.",
          "Na het positieve volgt kritiek: trotzdem, toch."),
    mk(f"{ARTIKEL}\n\nWelke tekstsoort is dit?",
       ["informatief", "prescriptief", "narratief", "literair"], 0,
       "Het artikel geeft informatie over een verschijnsel, met voor- en nadelen."),
    mk(f"{BRIEF}\n\nWaarom schrijft Jonas?",
       ["Hij wil het gesprek naar een andere dag verplaatsen.", "Hij wil zich kandidaat stellen voor een vakantiejob.", "Hij bedankt voor de job die hij gekregen heeft.", "Hij vraagt of hij zijn examen op een andere dag van de maand mag afleggen."], 0,
       "Wäre es möglich, das Gespräch auf den 14. Juni zu verschieben?"),
    inv(f"{BRIEF}\n\nOp welke dag in juni stelt Jonas voor te komen? Schrijf het getal.", ["14"],
        "Auf den 14. Juni."),
    tabel(f"{BRIEF}\n\nWat maakt deze brief formeel?",
          [("Sehr geehrte Frau Hoffmann", J), ("Ihre en Sie", J), ("Mit freundlichen Grüßen", J), ("het gebruik van du", F)],
          "Jonas gebruikt overal Sie. Du komt in de brief niet voor."),
    # Schrijven en interactie
    volgorde("Zet de delen van een formele klachtmail in de juiste volgorde.",
             ["Betreff: Bestellung Nr. 4471", "Sehr geehrte Damen und Herren,", "am 2. Mai habe ich bei Ihnen eine Jacke bestellt.",
              "Leider ist die Jacke zu klein.", "Könnten Sie mir bitte eine größere schicken?", "Mit freundlichen Grüßen"],
             "Onderwerp, aanhef, wat er gebeurde, het probleem, je vraag, groet."),
    koppel("Welke reactie past bij de situatie?",
           [["Je vriend is geslaagd voor zijn rijexamen.", "Herzlichen Glückwunsch!"], ["Je vriendin vertrekt op reis.", "Gute Reise!"],
            ["Iemand is ziek.", "Gute Besserung!"], ["Het is 31 december.", "Einen guten Rutsch!"]],
           ["Guten Appetit!"], "Felicitaties, goede reis, beterschap en een goede overgang naar het nieuwe jaar."),
    mk("Welke zin geeft beleefd je mening en een reden?",
       ["Meiner Meinung nach ist das keine gute Idee, weil es zu teuer ist.", "Das ist dumm.", "Ich finde, weil es teuer ist.", "Meiner Meinung nach, das ist keine gute Idee, weil es ist zu teuer und unpraktisch."], 0,
       "Meiner Meinung nach + persoonsvorm, en een reden met weil (persoonsvorm achteraan)."),
    open_("Schrijf in het Duits een kort bericht (drie zinnen) aan een Duitse vriend: je komt te laat voor jullie afspraak. Zeg waarom en stel een nieuw uur voor.",
          "Hallo Tim, es tut mir leid, ich komme zu spät, weil mein Bus Verspätung hat. Können wir uns um halb drei treffen? Bis gleich!",
          "Excuus (Es tut mir leid), reden met weil, voorstel met Können wir ...?"),
    # Cultuur en literatuur
    tabel("Klopt dit over de Duitstalige landen?",
          [("In Zwitserland schrijft men geen ß.", J), ("In Duitsland is 6 het beste cijfer.", F), ("De Duitstalige Gemeenschap ligt in het oosten van België.", J), ("Op zondag zijn de meeste Duitse winkels open.", F)],
          "In Duitsland is 1 het beste cijfer. Op zondag zijn de meeste winkels dicht."),
    koppel("Welke groet hoort bij welke streek?",
           [["Grüezi!", "Zwitserland"], ["Grüß Gott!", "Oostenrijk en Zuid-Duitsland"], ["Moin!", "Noord-Duitsland"]],
           ["Nederland"], "Grüezi in Zwitserland, Grüß Gott in Oostenrijk en Beieren, Moin in het noorden."),
    mk("Ein kurzes Gedicht: 'Der Herbst ist da, die Blätter fallen, / ich höre leise Schritte hallen.' Welk gevoel past het best?",
       ["rustig en wat weemoedig", "vrolijk en uitgelaten", "boos en opgewonden", "angstig en in paniek"], 0,
       "Vallende bladeren en zachte stappen: rustig en wat weemoedig."),
    keuze("Wie zijn beleving bij een gedicht verwoordt, schrijft bijvoorbeeld: Das Gedicht [[*hat mich berührt|hat mich gebaut|ist mir gelaufen]].",
          "Berühren: ontroeren."),
    # Woordenschat
    sorteer("Waar hoort het woord bij?", ["gezondheid", "wonen", "werk"],
            [["das Fieber", "gezondheid"], ["die Miete", "wonen"], ["der Lebenslauf", "werk"], ["die Apotheke", "gezondheid"], ["der Balkon", "wonen"], ["das Praktikum", "werk"]],
            "Koorts en apotheek: gezondheid. Huur en balkon: wonen. Cv en stage: werk."),
    tabel("Klopt de betekenis van deze valse vrienden?",
          [("bellen → blaffen", J), ("reiten → rijden met de auto", F), ("der Enkel → het kleinkind", J), ("also → ook", F)],
          "Reiten is paardrijden, also is dus."),
    keuze("Im Restaurant: [[*Die Rechnung|Die Karte|Der Kellner]], bitte! Wir möchten zahlen.",
          "Betalen: die Rechnung, de rekening."),
    inv("Hoe heet de huisarts of dokter in het Duits? Schrijf het woord zonder lidwoord (mannelijke vorm).", ["Arzt"],
        "Der Arzt, die Ärztin."),
    keuze("Bei Regen nehme ich [[*einen Regenschirm|eine Sonnenbrille|einen Badeanzug]] mit.",
          "Der Regenschirm: de paraplu."),
    mk("Je vriendin schrijft: 'Ich bin total enttäuscht.' Hoe voelt ze zich?",
       ["ontgoocheld", "opgelucht", "verliefd", "verrast en blij"], 0,
       "Enttäuscht: ontgoocheld."),
    keuze("Wir freuen uns schon [[*auf|über|vor]] das lange Wochenende.",
          "Het weekend moet nog komen: sich freuen auf."),
    # Grammatica
    keuze("Kannst du [[*mir|mich|ich]] morgen helfen?",
          "Helfen + datief: mir."),
    keuze("Das ist die Lehrerin, [[*die|der|den]] uns Deutsch unterrichtet.",
          "Onderwerp van de bijzin, vrouwelijk: die."),
    keuze("Wir haben [[*einen|ein|einem]] neuen Kühlschrank gekauft.",
          "Der Kühlschrank, lijdend voorwerp: einen."),
    keuze("Gestern [[*sind|haben|waren]] wir nach Antwerpen gefahren.",
          "Fahren (verplaatsing): Perfekt met sein."),
    inv("Zet in het Präteritum: Wir gehen ins Kino. → Wir ... ins Kino.", ["gingen"],
        "Gehen, ging, gegangen."),
    inv("Vul het voltooid deelwoord in: Hast du das Buch schon ...? (lesen)", ["gelesen"],
        "Lesen, las, gelesen."),
    keuze("Wenn ich mehr Zeit [[*hätte|habe|hatte]], würde ich ein Instrument lernen.",
          "Een onwerkelijke voorwaarde: Konjunktiv II, hätte."),
    tabel("Actief, passief of Futur I?",
          [("Die Straße wird repariert.", "passief"), ("Ich werde dich anrufen.", "Futur I"), ("Die Stadt repariert die Straße.", "actief"), ("Die Brücke wurde 1900 gebaut.", "passief")],
          "Werden + voltooid deelwoord: passief. Werden + infinitief: Futur I.", kolommen=["actief", "passief", "Futur I"]),
    mk("Die Zeitung schreibt: 'Die Polizei sagt, der Fahrer sei zu schnell gefahren.' Wat betekent sei hier?",
       ["De krant geeft door wat de politie zegt.", "De krant is er zelf zeker van.", "Het is een bevel van de politie aan alle bestuurders op de weg.", "De bestuurder zal te snel rijden."], 0,
       "Konjunktiv I in de indirecte rede."),
    volgorde("Zet de zin in de juiste volgorde.",
             ["Ich", "glaube,", "dass", "der Zug", "Verspätung", "hat"],
             "Na dass staat de persoonsvorm achteraan."),
    keuze("Ich lerne Deutsch, [[*denn|weil|obwohl]] ich möchte in Wien studieren.",
          "De persoonsvorm möchte staat op de tweede plaats: na denn blijft de hoofdzinvolgorde."),
    keuze("Ich stelle die Vase [[*auf den|auf dem|auf der]] Tisch.",
          "Wohin? Wechselpräposition + accusatief: auf den Tisch."),
    keuze("Mein Bruder ist [[*größer als|größer wie|so groß als]] ich.",
          "Vergrotende trap + als."),
    tabel("Is de zin correct?",
          [("Morgen fahre ich nach Berlin.", J), ("Morgen ich fahre nach Berlin.", F), ("Ich rufe dich heute Abend an.", J), ("Ich anrufe dich heute Abend.", F)],
          "Persoonsvorm op de tweede plaats, het scheidbare deel achteraan."),
    sleep("Das ist das Haus [[meiner]] Großeltern, [[in dem]] ich als Kind gespielt habe.",
          ["meinen", "das"], "Genitief meervoud: meiner Großeltern. In + datief, das Haus: in dem."),
    keuze("Wer kommt heute? – [[*Niemand|Nichts|Jemand]], wir sind ganz allein.",
          "Ganz allein: niemand."),
    keuze("Heute ist der [[*zweite|zwei|zweiten]] Oktober.",
          "Rangtelwoord na der: der zweite."),
    tabel("Klopt de uitspraak?",
          [("Het Duitse v in Vater klinkt als f.", J), ("ei in mein klinkt als ij.", F), ("sch in Schule klinkt als sj.", J)],
          "Ei klinkt als aai. V in Vater klinkt als f, sch als sj."),
]
