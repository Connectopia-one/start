# -*- coding: utf-8 -*-
from _b import *

TITEL = "Lectuur: het Latijn na de oudheid, van handschrift tot humanisme"
BRON = ("Eigen tekst van Connectopia, op basis van de Latijnse teksten in deze cursus (Augustinus, Boëthius, Hrotsvita, Geoffrey, Rubroek, de Carmina Burana, Piccolomini, Bembo, Marullus, Janus Secundus, Cleynaerts, Vesalius) en algemene naslagwerken over de overlevering van de klassieke teksten, zoals L. D. Reynolds en N. G. Wilson, Scribes and Scholars. "
        "Er werd niets uit die boeken overgenomen.")
INLEIDING = ("Waar gaat het over? Dit hoofdstuk heeft geen Latijnse tekst. In deze cursus las je niet alleen Romeinse auteurs, maar ook schrijvers uit de middeleeuwen en de renaissance. Hoe bleven de Latijnse teksten bewaard, en waarom bleef men eeuwenlang in het Latijn schrijven? "
             "Lees de tekst goed, tik op een onderstreept woord voor de betekenis.")
TEKST = """Hoe een tekst bewaard bleef

Van geen enkele Romeinse auteur hebben we het eigen handschrift. Wat we lezen, gaat terug op kopieën van kopieën. Een tekst bleef alleen bewaard als iemand hem telkens opnieuw overschreef. Papyrusrollen vergingen snel; vanaf de vierde eeuw schreef men daarom op perkament, in boeken met bladzijden: de codex. Wat niet werd overgeschreven, ging verloren. Van Livius bijvoorbeeld bleef maar een kwart van zijn geschiedenis bewaard.

De rol van de kloosters

Na de val van het West-Romeinse rijk (476) werden de kloosters de plaatsen waar men boeken bewaarde en kopieerde. In het scriptorium, de schrijfzaal, schreven monniken en nonnen niet alleen de bijbel en de kerkvaders over, maar ook heidense auteurs als Vergilius, Cicero en Ovidius. Rond 800 liet Karel de Grote overal scholen oprichten en oude teksten opzoeken. Er ontstond een nieuw, duidelijk schrift, de Karolingische minuskel, waarop onze kleine letters nog altijd teruggaan. De meeste klassieke teksten zijn bewaard dankzij kopieën uit die tijd.

Bij het overschrijven sloegen er fouten in. Een kopiist las een letter verkeerd, sloeg een regel over of verbeterde iets wat hij niet begreep. Filologen vergelijken daarom de bewaarde handschriften om de oorspronkelijke tekst zo goed mogelijk te herstellen. Zo'n wetenschappelijke uitgave met de varianten onderaan heet een editio critica.

Een levende taal

Het Latijn bleef in de middeleeuwen de taal van de kerk, de wetenschap, het recht en de diplomatie. Iedereen die studeerde, leerde het. Het veranderde ook: er kwamen nieuwe woorden bij, de spelling werd eenvoudiger (e voor ae) en de zinnen werden soms anders gebouwd, onder invloed van de volkstalen. Zo ontstonden heel verschillende teksten: de toneelstukken van Hrotsvita, de liederen van de Carmina Burana, de voorspellingen van Merlijn en de reisverslagen van Rubroek. Dit middeleeuwse Latijn is geen slecht Latijn, maar een taal die zich aanpaste aan een nieuwe wereld.

Terug naar de bronnen

In de veertiende eeuw begonnen Italiaanse geleerden als Petrarca de klassieke schrijvers opnieuw te bestuderen. Ze zochten in kloosterbibliotheken naar vergeten handschriften en wilden weer schrijven zoals Cicero en Vergilius. Hun motto was ad fontes: terug naar de bronnen. We noemen hen humanisten, naar de studia humanitatis: taal, literatuur, geschiedenis en filosofie. Toen de Grieken na 1453 uit Constantinopel vluchtten, zoals Marullus, brachten ze bovendien Griekse kennis mee.

De boekdrukkunst, rond 1450 uitgevonden door Gutenberg, verspreidde de teksten in duizenden exemplaren. In Leuven werd in 1517, op aandringen van Erasmus en met het geld van Hieronymus van Busleyden, het Collegium Trilingue opgericht, waar Latijn, Grieks en Hebreeuws onderwezen werden. Cleynaerts werkte in die traditie.

Neolatijn

Het Latijn dat humanisten en geleerden na 1400 schreven, heet Neolatijn. Het werd gebruikt voor gedichten (Janus Secundus, Bembo), brieven (Piccolomini, Cleynaerts), geschiedenis (Bembo) en wetenschap (Vesalius, later ook Newton). Pas in de achttiende en negentiende eeuw nam de volkstaal die rol helemaal over. Toch leeft het Latijn voort: in de woorden van onze taal, in wetenschappelijke namen en in teksten die we vandaag nog lezen."""
WOORDEN = Wl(
    ("perkament", "bewerkte dierenhuid om op te schrijven"),
    ("codex", "het boek met bladzijden"),
    ("scriptorium", "de schrijfzaal van een klooster"),
    ("minuskel", "een schrift met kleine letters"),
    ("editio", "editio critica: een wetenschappelijke uitgave"),
    ("fontes", "ad fontes: terug naar de bronnen"),
    ("humanitatis", "studia humanitatis: de studie van taal, literatuur, geschiedenis en filosofie"),
    ("Trilingue", "Collegium Trilingue: het drietalencollege in Leuven"),
    ("Neolatijn", "het Latijn van na de middeleeuwen"),
)

VRAGEN = [
    mk("Waarom hebben we geen eigen handschrift van een Romeinse auteur?",
       ["papyrus verging snel", "de Romeinen schreven niet", "alles werd verbrand door Nero", "ze schreven op steen"], 0,
       "Wat we lezen, gaat terug op kopieën van kopieën. Een tekst bleef alleen bewaard als hij telkens opnieuw werd overgeschreven."),
    tabel("Klopt dit over de codex?",
          [("Het is een boek met bladzijden.", J),
           ("Het werd vaak van perkament gemaakt.", J),
           ("Het werd pas na de uitvinding van de drukpers gebruikt.", F),
           ("Het is een papyrusrol.", F)],
          "Perkament is bewerkte dierenhuid, sterker dan papyrus. Het boek zoals wij het kennen, is een codex."),
    mk("Wat is een scriptorium?",
       ["een schrijfzaal", "een boekenwinkel in Rome", "een Romeinse school", "een drukkerij in Leuven"], 0,
       "Daar schreven monniken en nonnen teksten over, ook heidense auteurs zoals Vergilius en Cicero."),
    mk("Wat liet Karel de Grote doen rond 800?",
       ["scholen oprichten", "alle heidense boeken verbranden", "het Latijn overal verbieden", "de drukpers laten uitvinden"], 0,
       "Dankzij de Karolingische renaissance zijn de meeste klassieke teksten bewaard. De Karolingische minuskel is de voorloper van onze kleine letters."),
    tabel("Welke fouten maakten kopiisten?",
          [("Ze lazen een letter verkeerd.", J),
           ("Ze sloegen een regel over.", J),
           ("Ze schreven alleen teksten over die ze zelf bedacht hadden.", F),
           ("Ze maakten nooit fouten.", F)],
          "In de bijlage bij deze cursus zag je zelf zulke fouten, zoals ftigit voor fugit of vestutate voor vetustate."),
    mk("Wat doet een filoloog met verschillende handschriften?",
       ["hij vergelijkt ze", "hij kiest gewoon het mooiste", "hij verbrandt de oudste", "hij vertaalt ze in het Grieks"], 0,
       "Een wetenschappelijke uitgave met de varianten onderaan heet een editio critica."),
    keuze("Het middeleeuwse Latijn schrijft vaak [[*e voor ae|ae voor e|u voor o]]. Volgens de tekst is het [[*een taal die zich aanpaste|slecht Latijn|een dode taal]].",
          "Que voor quae, equore voor aequore: je zag het in de Carmina Burana en bij Rubroek."),
    tabel("Waarvoor gebruikte men het Latijn in de middeleeuwen?",
          [("In de kerk.", J),
           ("In de wetenschap.", J),
           ("In het recht.", J),
           ("Enkel in liedjes voor kinderen.", F),
           ("Enkel om met boeren op het land te spreken.", F)],
          "Iedereen die studeerde, leerde Latijn: het was de gemeenschappelijke taal van Europa."),
    mk("Wat betekent ad fontes?",
       ["terug naar de bronnen", "naar de rivier", "naar de kerk", "vooruit naar de toekomst"], 0,
       "Het motto van de humanisten: lees de oorspronkelijke teksten, niet de latere samenvattingen."),
    mk("Waarom heten de humanisten zo?",
       ["naar de studia humanitatis", "omdat ze menslievend waren", "omdat ze mensen ontleedden", "omdat ze geen geloof hadden"], 0,
       "De studia humanitatis: taal, literatuur, geschiedenis en filosofie, naar het voorbeeld van Cicero."),
    tabel("Klopt dit over de humanisten?",
          [("Petrarca was een van de eersten.", J),
           ("Ze zochten in kloosterbibliotheken naar vergeten handschriften.", J),
           ("Ze wilden het Latijn vervangen door het Grieks.", F),
           ("Ze vonden de klassieke schrijvers onbelangrijk.", F)],
          "Ook in deze cursus las je humanisten: Piccolomini, Bembo, Marullus, Janus Secundus en Cleynaerts."),
    mk("Waarom was het jaar 1453 belangrijk voor het humanisme?",
       ["Grieken vluchtten westwaarts", "Rome werd door de Turken veroverd", "de drukpers werd overal verboden", "Vergilius werd herontdekt"], 0,
       "Toen Constantinopel door de Turken veroverd werd, vluchtten veel Grieken, zoals Marullus, naar Italië en brachten Griekse kennis mee."),
    mk("Wat deed de boekdrukkunst voor de klassieke teksten?",
       ["ze verspreidde ze massaal", "ze vernietigde de handschriften", "ze vertaalde ze", "ze maakte ze duurder"], 0,
       "Rond 1450 vond Gutenberg de drukpers met losse letters uit. Een tekst kon nu in duizenden exemplaren verschijnen."),
    keuze("Het Collegium Trilingue in Leuven (1517) ontstond op aandringen van [[*Erasmus|Vesalius|Petrarca]]. Daar onderwees men [[*Latijn, Grieks en Hebreeuws|Latijn, Frans en Nederlands|Grieks, Arabisch en Latijn]].",
          "Drie talen om de bijbel en de klassieken in de oorspronkelijke taal te lezen."),
    mk("Wat is Neolatijn?",
       ["het Latijn van na 1400", "het Latijn van de Romeinen", "een nieuwe Romaanse taal", "het Latijn van de kerk vandaag"], 0,
       "Humanisten en geleerden schreven gedichten, brieven, geschiedenis en wetenschap in het Neolatijn."),
    koppel("Koppel de schrijver aan het soort tekst in het Neolatijn.",
           [["Janus Secundus", "liefdesgedichten"], ["Bembo", "geschiedenis van Venetië"], ["Cleynaerts", "brieven"], ["Vesalius", "geneeskunde"]],
           ["toneel voor kloosters"],
           "Hrotsvita schreef wel toneel voor een klooster, maar zij leefde in de tiende eeuw: middeleeuws Latijn."),
    tabel("Wanneer schreef men nog wetenschap in het Latijn?",
          [("In de zestiende eeuw, bij Vesalius.", J),
           ("In de zeventiende eeuw, bij Newton.", J),
           ("Na de val van Rome in 476 schreef geen geleerde nog wetenschap in het Latijn.", F),
           ("Al in de tiende eeuw schreef niemand nog in het Latijn.", F)],
          "Het Latijn bleef lang de taal van de wetenschap, omdat geleerden uit heel Europa elkaar zo konden lezen."),
    sleep("Vul aan: een schrijfzaal in een klooster heet een [[scriptorium]], een boek met bladzijden een [[codex]].",
          ["volumen", "lupanar"],
          "Twee woorden uit de geschiedenis van het boek."),
    mk("Waarom lezen we in deze cursus ook middeleeuwse en humanistische teksten?",
       ["Latijn bleef een levende taal", "er zijn geen Romeinse teksten", "ze zijn makkelijker", "ze zijn korter"], 0,
       "Het Latijn werd na de Romeinen nog duizend jaar gebruikt: de literatuur in het Latijn is veel rijker dan alleen de oudheid."),
    open_("Leg in je eigen woorden uit hoe een tekst van Vergilius tot bij jou kwam. Noem minstens drie stappen.",
          "Vergilius schreef op papyrus; zijn werk werd in Rome gekopieerd en verkocht. Vanaf de vierde eeuw werden de teksten overgeschreven in een codex op perkament. In de middeleeuwen kopieerden monniken ze in de kloosters, vooral rond 800 onder Karel de Grote, in de Karolingische minuskel. De humanisten zochten de handschriften op en bestudeerden ze; met de drukpers werden ze verspreid. Filologen vergelijken de handschriften en maken een editio critica, waarop de tekst in je cursus gebaseerd is.",
          "Denk aan papyrus, codex, kloosters, humanisten, drukpers en filologen."),
]
