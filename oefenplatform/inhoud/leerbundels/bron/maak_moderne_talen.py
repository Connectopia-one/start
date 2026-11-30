# -*- coding: utf-8 -*-
"""Leerbundels en oefenbundels bij de extra hoofdstukken voor moderne talen.

Kim, 30 november 2026: de richtingen moderne talen en Latijn-moderne talen
hebben zwaardere vakfiches voor Nederlands, Engels en Frans (2MT en 3MT,
Examencommissie, 2027). Zes extra hoofdstukken vullen de gewone vakken aan:

- Boost doorstroom Nederlands: taalfamilies, taalhandelingen en literatuur in context
- Beyond doorstroom Nederlands: visies op literatuur, het literaire bedrijf en adaptaties
- Boost doorstroom Engels en Frans: literaire teksten analyseren (genres en stijlfiguren)
- Beyond doorstroom Engels en Frans: idem, met genres, stijlfiguren en vertelperspectief

Vragen: ../../boost-doorstroom/bron/{nl_taalinzicht,en_literatuur,fr_literatuur}.py
en ../../beyond/bron/{nl_literatuurvisies,en3_literatuur,fr_stijlfiguren}.py.

Bronnen: de vakfiches Nederlands 1 en 2, Engels 1 en 2 en Frans 1 en 2 voor
moderne talen (2de graad, 2MT) en voor moderne talen en Latijn-moderne talen
(3de graad, 3MT) van de Examencommissie secundair onderwijs, 2027. Alle
voorbeelden zijn zelf geschreven, behalve het traditionele 'Peter Piper' en
'Sally sells sea shells', de versregel van Jean Racine uit Andromaque (1667)
en 'The pen is mightier than the sword' van Edward Bulwer-Lytton (1839), alle
publiek domein.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bundel

tabel = bundel.tabel
BOOST = "🚀 Boost doorstroom — 3de en 4de middelbaar"
BEYOND = "🌍 Beyond — 5de en 6de middelbaar"

NL_BOOST = "taalfamilies-taalhandelingen-en-literatuur-in-context-boost-doorstroom"
EN_BOOST = "literaire-teksten-analyseren-genres-en-stijlfiguren-boost-doorstroom"
FR_BOOST = EN_BOOST  # zelfde titel, ander vak: elk in de map van zijn vak
NL_BEYOND = "visies-op-literatuur-het-literaire-bedrijf-en-adaptaties-beyond"
EN_BEYOND = "literaire-teksten-analyseren-genres-stijlfiguren-en-vertelperspectief-beyond"
FR_BEYOND = EN_BEYOND

HOE = ["Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
       "Bij een stijlfiguur: noem ze, en zeg ook welk effect ze heeft.",
       "Het antwoordblad zit achteraan. Scheur het eraf voor je begint."]

MT = ("In de richting moderne talen gaan de taalvakken dieper: je bekijkt taal als een systeem, je analyseert "
      "literaire teksten en je gebruikt de juiste vakwoorden. Dit hoofdstuk zet dat extra stuk op een rij. "
      "Ook in een andere richting heb je er veel aan.")

STIJL_TABEL = [
    ["metafoor", "een beeld zonder 'zoals'", "Her eyes were stars. / Ma mère est un soleil."],
    ["vergelijking", "een beeld met 'zoals', like, as, comme", "He ran like the wind. / Fort comme un lion."],
    ["personificatie", "iets niet-menselijks doet iets menselijks", "The wind whispered. / La ville dort."],
    ["overdrijving", "iets groter maken dan het is", "I've told you a million times!"],
    ["eufemisme", "iets onaangenaams zachter zeggen", "We had to let him go. / Il nous a quittés."],
    ["herhaling", "een woord of zin keert terug, om te benadrukken", "Never, never, never give up."],
    ["alliteratie", "dezelfde beginmedeklinker", "Peter Piper picked a peck of pickled peppers."],
    ["assonantie", "dezelfde klinkerklank", "Go slow over the road."],
]

RIJM_TABEL = [
    ["gepaard rijm", "aabb", "rimes plates (of suivies)"],
    ["gekruist rijm", "abab", "rimes croisées"],
    ["omarmend rijm", "abba", "rimes embrassées"],
    ["binnenrijm", "rijm binnen één regel", "rime intérieure"],
    ["eindrijm", "rijm aan het einde van de regels", "rime finale"],
]

EXTRA_STIJL = [
    ["anafoor", "dezelfde woorden aan het begin van zinnen of verzen", "Every day I wait. Every day I hope."],
    ["metonymie", "iets noemen met een woord dat er nauw mee verbonden is", "The White House announced ... / boire un verre"],
    ["paradox", "lijkt tegenstrijdig, maar zegt iets waars", "Less is more. / Plus je le connais, moins je le comprends."],
    ["retorische vraag", "een vraag zonder echt antwoord, om iets te benadrukken", "Who wouldn't want to be happy?"],
    ["woordspeling", "spel met twee betekenissen of gelijke klank", "I lost interest. / Le temps passe, le thym reste."],
]


def genres_engels():
    return tabel(["hoofdgenre", "Engelse voorbeelden", "herken je aan"], [
        ["proza", "novel, novella, short story, detective story, fairy tale, fable, graphic novel, opinion piece", "verhalende tekst, geen verzen"],
        ["poëzie", "sonnet (14 regels), haiku (3 regels), limerick (5 regels, aabba), ballad", "verzen (lines) en strofen (stanzas)"],
        ["drama", "tragedy (loopt slecht af), comedy (loopt goed af, doet lachen)", "toneel, gespeeld"],
    ])


BUNDELS = {
    NL_BOOST: dict(
        vak="Nederlands", niveau=BOOST, titel="Taalfamilies, taalhandelingen en literatuur in context",
        onder="Hoe talen familie van elkaar zijn, hoe je met taal iets doet, en hoe een tekst vastzit aan zijn tijd.",
        secties=[
            dict(kop="Waarom dit hoofdstuk?", blokken=[("p", MT)]),
            dict(kop="Taalfamilies", blokken=[
                ("p", "Talen die uit dezelfde oude taal gegroeid zijn, vormen een <strong>taalfamilie</strong>. In Europa zijn er vier grote:"),
                ("kader", tabel(["familie", "talen", "samen gegroeid uit"], [
                    ["Germaans", "Nederlands, Engels, Duits, Afrikaans, Fries, Zweeds, Deens, Noors, IJslands", "het Oergermaans"],
                    ["Romaans", "Frans, Spaans, Portugees, Italiaans, Roemeens", "het Latijn"],
                    ["Slavisch", "Russisch, Oekraïens, Pools, Servo-Kroatisch", "het Oerslavisch"],
                    ["Keltisch", "Iers, Schots-Gaelisch, Bretoens, Welsh", "het Oerkeltisch"],
                ])),
                ("p", "Je ziet de familie aan <strong>lexicale gelijkenissen</strong>: woorden die in vorm en betekenis op elkaar lijken. "
                      "<em>huis – house – Haus</em> zijn Germaans; <em>maison</em> is Frans, Romaans, en lijkt er niet op. "
                      "<em>nacht – night – Nacht</em> tegenover <em>nuit – notte</em>, die allebei uit het Latijnse <em>nox</em> komen."),
                ("p", "Je ziet ze ook aan <strong>syntactische gelijkenissen en verschillen</strong>: de woordvolgorde. "
                      "Met S (subject, onderwerp), V (verb, werkwoord) en O (object, voorwerp) noemen we het Engels en het Frans "
                      "<strong>SVO-talen</strong>: <em>She writes a letter. Elle écrit une lettre.</em> Het Nederlands zet het werkwoord in een "
                      "bijzin achteraan: <em>... dat zij een brief schrijft</em>. Daarom noemt men het een <strong>SOV-taal</strong>."),
            ]),
            dict(kop="Het taalsysteem: klanken en zinnen", blokken=[
                ("p", "Bij een <strong>stemhebbende</strong> medeklinker trillen je stembanden: b, d, v, z. Bij een <strong>stemloze</strong> niet: p, t, f, s, k. "
                      "Leg je hand op je keel en zeg 'vvv' en 'fff'. Aan het einde van een woord wordt een stemhebbende klank stemloos: <em>hond</em> klinkt als 'hont'. "
                      "<strong>Articulatie</strong> is hoe je klanken vormt met mond, tong, tanden en lippen."),
                ("p", "Een <strong>overgankelijk</strong> werkwoord kan een lijdend voorwerp krijgen (<em>iets geven, kopen, zien, schrijven</em>). "
                      "Een <strong>onovergankelijk</strong> werkwoord niet (<em>slapen, lachen, vallen, lopen, sterven</em>)."),
                ("p", "In <em>De fiets die mijn zus kocht, staat in de gang</em> is <em>die mijn zus kocht</em> een <strong>betrekkelijke bijzin</strong>. "
                      "Het woord waarnaar <em>die</em> verwijst, <em>fiets</em>, is het <strong>antecedent</strong>. De werkwoorden achteraan in een bijzin "
                      "(<em>... dat ik morgen zal kunnen komen</em>) vormen de <strong>werkwoordelijke eindgroep</strong>."),
                ("p", "Het Nederlands kent <strong>genus</strong>: mannelijk, vrouwelijk en onzijdig, en de- en het-woorden. Het Engels heeft maar één bepaald lidwoord: <em>the</em>."),
            ]),
            dict(kop="Met taal iets doen: taalhandelingen", blokken=[
                ("p", "Elke boodschap heeft vier <strong>aspecten</strong>:"),
                ("kader", tabel(["aspect", "gaat over", "voorbeeld"], [
                    ["zakelijk", "de inhoud, de feiten", "De trein vertrekt om 8.12 uur."],
                    ["expressief", "het gevoel van de zender", "Ik ben zo blij voor jou!"],
                    ["relationeel", "de verhouding tussen zender en ontvanger", "Beste mevrouw, met alle respect ..."],
                    ["appellerend", "wat de zender wil dat de ontvanger doet", "Schrijf je vandaag nog in!"],
                ])),
                ("p", "Met taal doe je iets: <strong>taalhandelingen</strong> zijn beweren, meedelen, beloven, om informatie vragen, verzoeken, "
                      "je verontschuldigen, waarschuwen, groeten, bedanken."),
                ("p", "Een <strong>directe taalhandeling</strong> zegt rechtstreeks wat je wil: <em>Doe het raam dicht.</em> Een <strong>indirecte</strong> laat het raden: "
                      "<em>Wat is het hier koud!</em> (een verzoek als mededeling) of <em>Zou je even willen helpen?</em> (een verzoek als vraag). "
                      "Een directe taalhandeling kan bot overkomen; een indirecte kan verkeerd begrepen worden. "
                      "De communicatie is <strong>geslaagd als het effect overeenkomt met het doel</strong>."),
            ]),
            dict(kop="Literatuur in context", blokken=[
                ("p", "Gebeurtenissen in de maatschappij, de politiek en de cultuur beïnvloeden hoe een werk gemaakt wordt. Je legt dus verbanden tussen een tekst en zijn tijd."),
                ("kader", tabel(["periode", "kenmerken"], [
                    ["middeleeuwen", "ridderromans, abele spelen, toneel in de volkstaal"],
                    ["romantiek (19de eeuw)", "gevoel en fantasie; onder invloed van het nationalisme kwamen schrijvers op voor hun eigen taal en cultuur"],
                    ["realisme (19de eeuw)", "een reactie tegen de romantiek: het gewone leven zo getrouw mogelijk, ook wantoestanden zoals kinderarbeid"],
                ])),
                ("p", "Een <strong>adaptatie</strong> is een bewerking van een tekst tot een film, theatervoorstelling of musical. Vergelijk: welke verhaallijnen "
                      "en personages zijn weggelaten, hoe toont de film het vertelperspectief (muziek, lange beelden, een stem), hoe komt de ruimte in beeld? "
                      "Een adaptatie hoeft het boek niet scène per scène te volgen."),
                ("p", "Je legt ook uit in welke mate een tekst <strong>relevant</strong> is: voor jouw leefwereld, voor onze samenleving, of voor de samenleving waarin hij ontstond. "
                      "Een verhaal over kinderarbeid uit de negentiende eeuw doet nadenken over uitbuiting vandaag."),
            ]),
        ],
        onthoud=["Germaans, Romaans (uit het Latijn), Slavisch, Keltisch.",
                 "Engels en Frans: SVO. Nederlandse bijzin: werkwoord achteraan (SOV).",
                 "Stemhebbend b, d, v, z; stemloos p, t, f, s, k.",
                 "Overgankelijk = kan een lijdend voorwerp krijgen. Antecedent = woord waarnaar die/dat verwijst.",
                 "Vier aspecten: zakelijk, expressief, relationeel, appellerend.",
                 "Direct zegt het, indirect laat het raden. Geslaagd = effect past bij doel.",
                 "Romantiek: gevoel en nationalisme. Realisme: het gewone leven, reactie op de romantiek."],
    ),
    NL_BEYOND: dict(
        vak="Nederlands", niveau=BEYOND, titel="Visies op literatuur, het literaire bedrijf en adaptaties",
        onder="Wat literatuur volgens verschillende visies moet doen, wie rond een boek meebeslist, en hoe een boek een film of beeldverhaal wordt.",
        secties=[
            dict(kop="Waarom dit hoofdstuk?", blokken=[("p", MT)]),
            dict(kop="Visies op literatuur", blokken=[
                ("p", "Een <strong>visie op literatuur</strong> zegt wat literatuur volgens iemand moet of mag doen. Er bestaan verschillende visies naast elkaar, en één werk kan meer dan één functie hebben."),
                ("kader", tabel(["visie", "literatuur moet ...", "zo klinkt het"], [
                    ["autonomie, l'art pour l'art", "op zichzelf staan; kunst om de kunst, geen ander doel", "Mijn gedicht moet niemand iets leren, alleen mooi zijn."],
                    ["engagement", "de wereld verbeteren, misstanden aanklagen", "Mijn roman moet de lezer wakker schudden over armoede."],
                    ["volksverheffing (een vorm van engagement)", "gewone mensen ontwikkelen en vormen", "Boeken moeten het volk vooruithelpen."],
                    ["entertainment", "ontspannen", "Een thriller waarbij je even alles vergeet."],
                    ["identiteitsontwikkeling", "je helpen ontdekken wie je bent", "Je herkent je in een personage dat haar plek zoekt."],
                ])),
                ("p", "Geëngageerde literatuur en ontspanning sluiten elkaar niet uit: een spannend boek kan ook een boodschap hebben."),
            ]),
            dict(kop="Context, tijdsgeest en receptie", blokken=[
                ("p", "De <strong>tijdsgeest</strong> (ook: zeitgeist) is de heersende manier van denken en voelen in een periode. Je begrijpt een werk beter als je de literair-historische context kent."),
                ("p", "Het <strong>modernisme</strong> ontstond in een tijd van politieke onrust, economische crises en oorlogsdreiging. Het vormde een breuk met het realisme van de negentiende eeuw: "
                      "verhalen springen in de tijd en tonen versnipperde gedachten. Modernisten vragen zich af of het nog mogelijk is om de wereld te kennen."),
                ("p", "De <strong>receptie</strong> is hoe een werk ontvangen wordt: hoe werd het onthaald toen het verscheen, wat vonden recensenten, stelde het bestaande "
                      "<strong>denkkaders</strong> in vraag (deed het lezers twijfelen aan wat ze vanzelfsprekend vonden)? De receptie verandert: een werk dat slecht onthaald werd, kan later belangrijk worden."),
            ]),
            dict(kop="Het literaire bedrijf", blokken=[
                ("p", "Het <strong>literaire bedrijf</strong> zijn alle mensen en organisaties rond het boek. Ze bepalen mee welke boeken aandacht krijgen."),
                ("kader", tabel(["speler", "rol"], [
                    ["uitgeverij", "kiest manuscripten, laat ze nalezen, drukken en verspreidt ze; weigert soms wat moeilijk verkoopt"],
                    ["recensent of literatuurcriticus", "schrijft een beoordeling (recensie) in krant of tijdschrift; heeft invloed op wie het boek leest"],
                    ["literaire prijs", "zet een boek in de kijker en verhoogt vaak de verkoop; maakt nog geen eensgezindheid bij recensenten"],
                    ["literatuurwetenschap", "onderzoekt en onderwijst literatuur, bepaalt mee wat als belangrijk geldt"],
                    ["bibliotheek, boekenbeurs, poëziefestival, leesclub, schrijversbezoek", "maken boeken bereikbaar en ondersteunen de literatuurbeleving"],
                    ["sociale media", "lezers raden elkaar boeken aan en kunnen een boek tot bestseller maken"],
                ])),
                ("p", "De weg van een boek: de schrijver levert een manuscript, de uitgeverij kiest en verzorgt het, het boek wordt gedrukt en verspreid, en dan bespreken recensenten het."),
            ]),
            dict(kop="Adaptaties", blokken=[
                ("p", "Een <strong>adaptatie</strong> is een bewerking naar een ander medium: een film, een theatervoorstelling, een musical, een graphic novel (het verhaal in beelden en tekst). "
                      "De maker mag scènes schrappen, personages samenvoegen of het einde veranderen, bijvoorbeeld om aan te sluiten bij een nieuw publiek. Een adaptatie is niet vanzelf minder waardevol."),
                ("p", "Een ik-verteller kan in een film een <strong>voice-over</strong> worden: een stem die over de beelden vertelt. In een graphic novel staan gedachten in tekstvakken. "
                      "Vergelijk dus sfeer, geschrapte personages, perspectief en einde, niet de kaft of het ISBN-nummer."),
                ("p", "Literair bedrijf en adaptaties versterken elkaar: als een verfilming uitkomt, brengt een uitgeverij het boek vaak opnieuw uit met een filmfoto op de kaft."),
            ]),
        ],
        onthoud=["L'art pour l'art = autonomie: het werk staat op zichzelf.",
                 "Engagement wil veranderen; volksverheffing is daar een vorm van.",
                 "Andere functies: entertainment en identiteitsontwikkeling.",
                 "Modernisme: onrust, crisis, oorlogsdreiging; breuk met het realisme.",
                 "Receptie = hoe een werk ontvangen wordt, en dat verandert.",
                 "Literair bedrijf: uitgeverij, recensent, prijzen, wetenschap, bibliotheken, evenementen, sociale media.",
                 "Adaptatie: film, theater, musical, graphic novel; voice-over voor de ik-verteller."],
    ),
}

BUNDELS_EN_BOOST = dict(
    vak="Engels", niveau=BOOST, titel="Literaire teksten analyseren: genres en stijlfiguren",
    onder="De Engelse woorden om over een verhaal of gedicht te praten: genres, bouwstenen, stijlfiguren, rijm en zinsdelen.",
    secties=[
        dict(kop="Waarom dit hoofdstuk?", blokken=[("p", MT)]),
        dict(kop="Fictie, non-fictie en genres", blokken=[
            ("p", "<strong>Fictie</strong> is verzonnen (a fairy tale, a fable, a detective story, a novel). <strong>Non-fictie</strong> gaat over de werkelijkheid (an opinion piece, a newspaper report)."),
            ("kader", genres_engels()),
            ("p", "A <strong>fable</strong> is een kort verhaal met dieren die als mensen handelen, met een les. A <strong>short story</strong> is een kortverhaal. "
                  "A <strong>novella</strong> is korter dan a <strong>novel</strong>. Ook een graphic novel, een strip of een film analyseer je met dezelfde begrippen."),
        ]),
        dict(kop="De bouwstenen van een verhaal", blokken=[
            ("kader", tabel(["Engels", "Nederlands", "uitleg"], [
                ["character, main character", "personage, hoofdpersonage", "wie speelt mee"],
                ["setting", "tijd en ruimte", "wanneer en waar"],
                ["plot", "verhaallijn", "wat er gebeurt"],
                ["plot twist", "wending", "een onverwachte verandering"],
                ["theme", "thema", "waar het eigenlijk over gaat: vriendschap, opgroeien"],
                ["flashback / flashforward", "terugblik / vooruitblik", "sprong terug of vooruit in de tijd"],
                ["first-person narrator", "ik-verteller", "'I opened the door ...'"],
                ["contrast", "contrast", "tegengestelden naast elkaar, zoals een rijke prins en een arme bedelaar"],
            ])),
            ("p", "De plot is niet hetzelfde als het thema. Bij een ik-verteller weet je niet meer dan de verteller: dat maakt een verhaal spannend. "
                  "Een klassieke verhaallijn: je leert personages en setting kennen, er ontstaat een probleem, de spanning stijgt tot een wending, het verhaal loopt af."),
            ("p", "In een gedicht is <strong>a line</strong> een versregel en <strong>a stanza</strong> een strofe. Wat in een lied na elke strofe terugkomt, is <strong>the chorus</strong> of refrain."),
        ]),
        dict(kop="Stijlfiguren", blokken=[
            ("kader", tabel(["stijlfiguur", "wat", "voorbeeld"], STIJL_TABEL)),
            ("p", "Een metafoor en een vergelijking vergelijken allebei twee dingen; de vergelijking gebruikt <em>like</em> of <em>as</em> ('as busy as a bee'). "
                  "'Time is a thief' is dus een metafoor. Een eufemisme verzacht ('passed away', 'between jobs'). Alliteratie en assonantie werken met klank ('Sally sells sea shells')."),
        ]),
        dict(kop="Rijm", blokken=[
            ("kader", tabel(["soort", "schema", "in het Frans"], RIJM_TABEL)),
            ("p", "'The cat sat on the mat' heeft binnenrijm. Bij een <strong>enjambement</strong> loopt een zin door in de volgende versregel; het is geen rijmschema."),
        ]),
        dict(kop="Zinsdelen en woordsoorten", blokken=[
            ("kader", tabel(["zinsdeel", "Engels", "voorbeeld"], [
                ["lijdend voorwerp", "direct object", "She painted <u>the door</u>."],
                ["meewerkend voorwerp", "indirect object", "She gave <u>him</u> a book."],
                ["voorzetselvoorwerp", "prepositional object", "He waited <u>for the bus</u>."],
                ["bijwoordelijke bepaling", "adverbial", "<u>Yesterday</u> I saw a fox."],
                ["naamwoordelijk deel van het gezegde", "subject complement", "She is <u>a teacher</u>."],
                ["bepaling van gesteldheid", "object complement", "She made him <u>angry</u>. They named the puppy <u>Max</u>."],
            ])),
            ("p", "<em>Ouch! Wow! Phew!</em> zijn <strong>tussenwerpsels</strong> (interjections). Andere woordsoorten: adverb (quickly), conjunction (and), preposition (under), article (the)."),
        ]),
    ],
    onthoud=["Proza, poëzie (sonnet 14, limerick 5, haiku 3), drama (tragedy slecht, comedy goed).",
             "Setting = tijd en ruimte; plot = wat gebeurt; theme = waar het om draait.",
             "Metafoor zonder like/as, vergelijking met like/as.",
             "Eufemisme verzacht, overdrijving vergroot, personificatie maakt menselijk.",
             "Alliteratie: beginmedeklinker. Assonantie: klinkerklank.",
             "aabb gepaard, abab gekruist, abba omarmend; enjambement = zin loopt door.",
             "Object complement: She made him angry."],
)

BUNDELS_FR_BOOST = dict(
    vak="Frans", niveau=BOOST, titel="Literaire teksten analyseren: genres en stijlfiguren",
    onder="De Franse woorden om over een verhaal of gedicht te praten: genres, bouwstenen, stijlfiguren, rijm en zinsdelen.",
    secties=[
        dict(kop="Waarom dit hoofdstuk?", blokken=[("p", MT)]),
        dict(kop="Fictie, non-fictie en genres", blokken=[
            ("kader", tabel(["hoofdgenre", "Franse voorbeelden", "herken je aan"], [
                ["proza", "un roman, une nouvelle, un conte (sprookje), une fable (dieren en een moraal), un roman policier (detective), une bande dessinée", "verhalende tekst"],
                ["poëzie", "un sonnet (14 verzen), un haïku (Japanse dichtvorm, 3 korte regels)", "des vers en des strophes"],
                ["drama: une pièce de théâtre", "une tragédie (loopt slecht af), une comédie (doet lachen, loopt goed af)", "gespeeld"],
            ])),
            ("p", "Un article d'opinion is non-fictie. Une bande dessinée analyseer je met dezelfde begrippen als een roman."),
        ]),
        dict(kop="De bouwstenen van een verhaal", blokken=[
            ("kader", tabel(["Frans", "Nederlands"], [
                ["le personnage principal / secondaire", "hoofdpersonage / nevenpersonage"],
                ["le narrateur, la narratrice", "de verteller (niet de auteur!)"],
                ["le cadre", "tijd en ruimte"],
                ["le thème", "waar het eigenlijk over gaat: l'amitié, la liberté"],
                ["un rebondissement", "een onverwachte wending"],
                ["un flashback / un flashforward", "terugblik / vooruitblik"],
                ["un vers, une strophe, un refrain", "versregel, strofe, refrein"],
            ])),
            ("p", "« Je suis entrée dans la classe ... » heeft een ik-verteller; « Léa regardait la maison » een zij-verteller. Bij een ik-verteller weet je niet meer dan de verteller. "
                  "Een verhaal loopt van la situation initiale over l'élément perturbateur en les péripéties naar le dénouement. Contrast: een lawaaierige stad tegenover een stil dorp."),
        ]),
        dict(kop="Stijlfiguren", blokken=[
            ("kader", tabel(["stijlfiguur", "Frans", "voorbeeld"], [
                ["metafoor", "la métaphore", "Ma mère est un soleil. Cet homme est un ours."],
                ["vergelijking", "la comparaison (met comme)", "Il est fort comme un lion."],
                ["personificatie", "la personnification", "La ville dort sous la neige."],
                ["overdrijving", "l'hyperbole", "J'ai attendu mille ans ! Je meurs de faim !"],
                ["eufemisme", "l'euphémisme", "Il nous a quittés. On l'a remercié (= ontslagen)."],
                ["herhaling", "la répétition", "een vers dat in elke strofe terugkomt"],
                ["alliteratie", "l'allitération", "Pour qui sont ces serpents qui sifflent sur vos têtes ? (Racine)"],
                ["assonantie", "l'assonance", "herhaling van een klinkerklank"],
            ])),
        ]),
        dict(kop="Rijm", blokken=[
            ("kader", tabel(["soort", "schema", "in het Frans"], RIJM_TABEL)),
            ("p", "Bij een <strong>enjambement</strong> loopt de zin door naar het volgende vers."),
        ]),
        dict(kop="Zinsdelen en tussenwerpsels", blokken=[
            ("kader", tabel(["zinsdeel", "voorbeeld"], [
                ["le sujet", "<u>Mon frère</u> joue au foot."],
                ["le COD", "Marie lit <u>un livre</u>."],
                ["le COI (met à)", "Il parle <u>à sa mère</u>. Je <u>lui</u> donne un cadeau."],
                ["l'attribut du sujet", "Elle est <u>contente</u>."],
                ["le complément circonstanciel", "<u>Demain</u>, nous partons <u>à Paris</u>."],
            ])),
            ("p", "<em>Ouf ! Aïe ! Hélas !</em> zijn <strong>interjections</strong>, tussenwerpsels. Andere woordsoorten: un pronom (il, elle), un verbe (pleut, lit), un adjectif (content), un nom (livre). In « Hélas, il pleut. » staan une interjection, un pronom en un verbe."),
        ]),
    ],
    onthoud=["Proza, poëzie (sonnet 14 verzen, haïku 3 regels), drama (tragédie, comédie).",
             "Le narrateur is niet l'auteur.",
             "Métaphore zonder comme, comparaison met comme.",
             "Rimes plates aabb, croisées abab, embrassées abba.",
             "COD zonder voorzetsel, COI met à, attribut na être."],
)

BUNDELS_EN_BEYOND = dict(
    vak="Engels", niveau=BEYOND, titel="Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief",
    onder="Genres, personages en vertellers, stijlfiguren en rijm, en hoe je je eigen beleving van een tekst onderbouwt.",
    secties=[
        dict(kop="Waarom dit hoofdstuk?", blokken=[("p", MT)]),
        dict(kop="Genres", blokken=[
            ("kader", tabel(["genre", "uitleg"], [
                ["dystopia", "een toekomstige samenleving die helemaal misgelopen is; waarschuwt voor gevaren"],
                ["utopia", "een ideale samenleving"],
                ["historical novel", "een verzonnen verhaal in een echte periode uit het verleden"],
                ["fantasy", "een magische wereld met draken en tovenaars"],
                ["science fiction", "wetenschap en techniek in de toekomst: robots, nieuwe uitvindingen, niet altijd ruimtereizen"],
                ["slam poetry", "poëzie die je live voordraagt, vaak in een wedstrijd; herhaling en klank helpen de luisteraar"],
                ["sonnet, haiku, limerick", "14 regels; 3 korte regels zonder vast rijm; 5 grappige regels"],
            ])),
            ("p", "An opinion piece is non-fictie."),
        ]),
        dict(kop="Personages en vertellers", blokken=[
            ("p", "The <strong>protagonist</strong> is het hoofdpersonage, the <strong>antagonist</strong> de tegenspeler. Dat zegt niets over goed of slecht, "
                  "en de antagonist kan ook de natuur of de samenleving zijn. Een nevenpersonage kan het verhaal een wending geven."),
            ("kader", tabel(["verteller", "kenmerk", "effect"], [
                ["ik-verteller", "I ...", "je beleeft alles van dichtbij, en weet enkel wat dat personage weet"],
                ["personele verteller", "he/she, vanuit één personage: 'She wondered if he had read the letter.'", "dicht bij één personage, met wat afstand"],
            ])),
            ("p", "<strong>Gelaagdheid</strong>: een tekst heeft meer dan één betekenislaag. Een fabel over een vos die koning wordt, gaat ook over macht bij mensen. "
                  "Een flashforward springt vooruit: 'twenty years later ...'."),
        ]),
        dict(kop="Stijlfiguren", blokken=[
            ("kader", tabel(["stijlfiguur", "wat", "voorbeeld"], STIJL_TABEL + EXTRA_STIJL)),
            ("p", "Meer metonymie: 'Downing Street refused to comment', 'the crown' voor de koning, 'Hollywood' voor de filmindustrie, "
                  "en 'The pen is mightier than the sword' (Bulwer-Lytton, 1839): de pen voor het geschreven woord. "
                  "Een retorische vraag laat de luisteraar meedenken en instemmen. Een anafoor prent een boodschap in."),
        ]),
        dict(kop="Rijm en opbouw", blokken=[
            ("kader", tabel(["soort", "schema", "in het Frans"], RIJM_TABEL)),
            ("p", "Bij een enjambement loopt een zin door over twee versregels. Bij de opbouw van een tekst kijk je hoe de inleiding de aandacht trekt, waarnaar "
                  "verwijswoorden verwijzen en welke tekst het doel het best bereikt."),
        ]),
        dict(kop="Literatuurbeleving", blokken=[
            ("p", "Je bespreekt hoe de fictie verschilt van de realiteit, hoe de tekst denkkaders in vraag stelt, en of je akkoord gaat met recensenten. "
                  "Je mag een boek slecht vinden of het oneens zijn met een recensent, als je je mening met de tekst onderbouwt."),
        ]),
    ],
    onthoud=["Dystopia waarschuwt, utopia is ideaal, historical novel = fictie in een echte tijd.",
             "Protagonist = hoofdpersoon, antagonist = tegenkracht (ook de samenleving).",
             "Personele verteller: hij/zij, vanuit één personage.",
             "Anafoor begin, metonymie verbonden woord, paradox tegenstrijdig maar waar.",
             "Retorische vraag: geen antwoord verwacht. Pun = woordspeling.",
             "Gelaagdheid = meer dan één betekenislaag."],
)

BUNDELS_FR_BEYOND = dict(
    vak="Frans", niveau=BEYOND, titel="Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief",
    onder="Genres (ook slam, rap en chanson), personages en vertellers, stijlfiguren en rijm, en je eigen beleving.",
    secties=[
        dict(kop="Waarom dit hoofdstuk?", blokken=[("p", MT)]),
        dict(kop="Genres", blokken=[
            ("kader", tabel(["genre", "uitleg"], [
                ["le roman historique", "een verzonnen verhaal in een echte periode"],
                ["la science-fiction", "wetenschap en techniek in de toekomst"],
                ["la fantasy", "een magische wereld met draken"],
                ["le roman policier", "een speurder zoekt een dader"],
                ["le slam", "poëzie die je live brengt, met ritme en klank"],
                ["le rap", "tekst op een ritme en een beat, vaak met binnenrijm en woordspelingen"],
                ["la chanson", "gezongen tekst met strofen en refrein"],
                ["le sonnet", "gedicht van veertien verzen"],
            ])),
            ("p", "Ook liedteksten, slam en rap zijn literaire teksten. Un article de presse is non-fictie."),
        ]),
        dict(kop="Personages, vertellers en beleving", blokken=[
            ("p", "Le <strong>protagoniste</strong> is het hoofdpersonage, l'<strong>antagoniste</strong> de tegenspeler; dat kan ook een groep of de samenleving zijn. "
                  "Un personnage secondaire kan het verhaal doen kantelen. Un rebondissement is een onverwachte wending. Le cadre is tijd en plaats."),
            ("p", "Le narrateur of la narratrice is de verteller, niet de auteur. Een <strong>personele verteller</strong> vertelt in de derde persoon vanuit één personage "
                  "(« Il pensait qu'elle ne viendrait plus »). Bij een ik-verteller kan de lezer misleid worden. Een flashforward: « Des années plus tard, il comprendrait enfin. »"),
            ("p", "<strong>Gelaagdheid</strong> (plusieurs niveaux de lecture): een fabel over een vos gaat ook over macht bij mensen. "
                  "Une critique is een recensie met een onderbouwd oordeel; je mag het er oneens mee zijn als je je mening onderbouwt. "
                  "Bij literatuurbeleving bespreek je ook wat de tekst zegt over de samenleving, hoe hij verschilt van de realiteit en welke denkkaders hij in vraag stelt."),
        ]),
        dict(kop="Stijlfiguren", blokken=[
            ("kader", tabel(["stijlfiguur", "Frans", "voorbeeld"], [
                ["metafoor", "la métaphore", "Elle a une volonté de fer."],
                ["vergelijking", "la comparaison", "Il est rapide comme l'éclair."],
                ["personificatie", "la personnification", "Le vent hurlait et les arbres pleuraient."],
                ["eufemisme", "l'euphémisme", "Il a rendu l'âme. Il s'est éteint paisiblement."],
                ["anafoor", "l'anaphore", "Il faut lire. Il faut rêver. Il faut vivre."],
                ["metonymie", "la métonymie", "boire un verre; toute la salle applaudit; L'Élysée a réagi; lire tout Victor Hugo"],
                ["paradox", "le paradoxe", "Plus je cours, moins j'avance."],
                ["retorische vraag", "la question rhétorique", "Qui n'a jamais rêvé de voler ?"],
                ["woordspeling", "le jeu de mots, le calembour", "Le temps passe, le thym reste."],
                ["alliteratie / assonantie", "l'allitération / l'assonance", "le vent violent vole / une plume brune"],
            ])),
            ("p", "Een anafoor herhaalt aan het <strong>begin</strong>, en laat een idee beter hangen. Een retorische vraag verwacht geen echt antwoord."),
        ]),
        dict(kop="Rijm", blokken=[
            ("kader", tabel(["soort", "schema", "in het Frans"], RIJM_TABEL)),
            ("p", "« La nuit, la pluie luit sur la rue » heeft une rime intérieure. Bij een enjambement lees je door naar het volgende vers."),
        ]),
    ],
    onthoud=["Slam, rap en chanson zijn ook literatuur.",
             "Protagoniste / antagoniste; le narrateur ≠ l'auteur.",
             "Personele verteller: derde persoon, één personage.",
             "Anaphore begin, métonymie verbonden woord, paradoxe tegenstrijdig maar waar.",
             "Rimes plates aabb, croisées abab, embrassées abba, rime intérieure in één vers."],
)

# Engels en Frans hebben dezelfde titel per niveau. Een woordenboek kan een
# sleutel maar één keer hebben; daarom staan de Franse bundels in
# maak_moderne_talen_frans.py. De pdf's komen elk in de map van hun vak.
BUNDELS[EN_BOOST] = BUNDELS_EN_BOOST
BUNDELS[EN_BEYOND] = BUNDELS_EN_BEYOND

ONDER = "{aantal} oefeningen op papier, met een antwoordblad achteraan."
W = "190px"


def oefen(b, reeksen):
    return dict(vak=b["vak"], niveau=b["niveau"], titel=b["titel"], onder=ONDER, hoe=HOE, reeksen=reeksen)


OEFENBUNDELS = {
    "oefenbundel-" + NL_BOOST: oefen(BUNDELS[NL_BOOST], [
        dict(kop="Taalfamilies", opdracht="Tot welke taalfamilie hoort de taal: Germaans, Romaans, Slavisch of Keltisch?", oefeningen=[
            ("rij", [("Zweeds", "Germaans"), ("Roemeens", "Romaans"), ("Pools", "Slavisch"), ("Bretoens", "Keltisch"),
                     ("Afrikaans", "Germaans"), ("Portugees", "Romaans"), ("Oekraïens", "Slavisch"), ("Welsh", "Keltisch")], "", W),
            ("kies", "Uit welke taal zijn de Romaanse talen gegroeid?", ["het Oergermaans", "het Latijn", "het Grieks"], 1),
            ("open", "<em>huis – house – Haus</em> tegenover <em>maison</em>. Wat leer je daaruit over die talen?",
             "Nederlands, Engels en Duits hebben lexicale gelijkenissen: ze zijn Germaans. Het Frans is Romaans en lijkt hier niet op.", 2),
            ("waar", "In een Nederlandse bijzin staat het werkwoord achteraan: men noemt het Nederlands daarom een SOV-taal.", True),
            ("waar", "Het Engels en het Frans zijn SOV-talen.", False),
        ]),
        dict(kop="Klanken en zinnen", opdracht="", oefeningen=[
            ("rij", [("b", "stemhebbend"), ("p", "stemloos"), ("z", "stemhebbend"), ("f", "stemloos"), ("d", "stemhebbend"), ("k", "stemloos")],
             "Stemhebbend of stemloos?", W),
            ("kort", "Hoe klinkt de laatste klank van <em>hond</em>?", "als een t (stemloos)", "150px"),
            ("rij", [("geven", "overgankelijk"), ("slapen", "onovergankelijk"), ("kopen", "overgankelijk"), ("vallen", "onovergankelijk")],
             "Overgankelijk of onovergankelijk?", W),
            ("kort", "<em>De fiets die mijn zus kocht, staat in de gang.</em> Wat is het antecedent?", "fiets", "150px"),
            ("kort", "<em>... dat ik morgen zal kunnen komen.</em> Wat is de werkwoordelijke eindgroep?", "zal kunnen komen", "150px"),
        ]),
        dict(kop="Taalhandelingen", opdracht="", oefeningen=[
            ("rij", [("De trein vertrekt om 8.12 uur.", "zakelijk"), ("Ik ben zo blij voor jou!", "expressief"),
                     ("Schrijf je vandaag nog in!", "appellerend"), ("Beste mevrouw, met alle respect ...", "relationeel")],
             "Welk aspect van de boodschap staat voorop?", W),
            ("rij", [("Wat is het hier koud!", "indirect verzoek"), ("Doe het raam dicht.", "direct verzoek"),
                     ("Zou je even willen helpen?", "indirect verzoek")], "Direct of indirect? Welke taalhandeling?", W),
            ("kies", "Wanneer is communicatie geslaagd?", ["als de zender veel woorden gebruikt", "als het effect overeenkomt met het doel", "als de ontvanger antwoordt"], 1),
            ("open", "Zet de directe taalhandeling <em>Geef me het zout.</em> om in een indirecte.", "bijvoorbeeld: Kan je me het zout even geven?", 1),
        ]),
        dict(kop="Literatuur in context", opdracht="", oefeningen=[
            ("rij", [("gevoel en fantasie, opkomen voor de eigen taal", "romantiek"), ("het gewone leven, ook kinderarbeid", "realisme"),
                     ("ridderromans en abele spelen", "middeleeuwen")], "Welke periode?", W),
            ("waar", "Het realisme was een reactie tegen de romantiek.", True),
            ("waar", "Een adaptatie moet het boek scène per scène volgen.", False),
            ("open", "Noem twee dingen die je vergelijkt tussen een boek en zijn verfilming.",
             "bijvoorbeeld: weggelaten verhaallijnen of personages, hoe het vertelperspectief getoond wordt, hoe de ruimte in beeld komt", 2),
            ("open", "Waarom kan een verhaal over kinderarbeid uit de negentiende eeuw vandaag nog relevant zijn?",
             "Het doet nadenken over uitbuiting en kinderarbeid vandaag.", 2),
        ]),
    ]),
    "oefenbundel-" + NL_BEYOND: oefen(BUNDELS[NL_BEYOND], [
        dict(kop="Visies op literatuur", opdracht="Welke visie past bij de uitspraak?", oefeningen=[
            ("rij", [("Mijn gedicht moet niemand iets leren, alleen mooi zijn.", "autonomie (l'art pour l'art)"),
                     ("Mijn roman moet de lezer wakker schudden over armoede.", "engagement"),
                     ("Boeken moeten het volk vooruithelpen.", "volksverheffing"),
                     ("Een thriller om even alles te vergeten.", "entertainment"),
                     ("Je herkent je in een personage dat zijn plek zoekt.", "identiteitsontwikkeling")], "", "210px"),
            ("waar", "Een spannend boek kan ook een geëngageerde boodschap hebben.", True),
            ("waar", "Volksverheffing is een vorm van l'art pour l'art.", False),
        ]),
        dict(kop="Context en receptie", opdracht="", oefeningen=[
            ("kies", "In welke tijd ontstond het modernisme?", ["in een rustige tijd van welvaart", "in een tijd van politieke onrust, crisis en oorlogsdreiging", "in de middeleeuwen"], 1),
            ("kort", "Met welke stroming brak het modernisme?", "het realisme", "150px"),
            ("kort", "Hoe heet de heersende manier van denken en voelen in een periode?", "de tijdsgeest", "150px"),
            ("open", "Wat is de receptie van een werk? Kan ze veranderen?", "Hoe een werk ontvangen wordt. Ja: een werk dat slecht onthaald werd, kan later belangrijk worden.", 2),
        ]),
        dict(kop="Het literaire bedrijf", opdracht="Wie doet het?", oefeningen=[
            ("rij", [("kiest manuscripten en laat ze drukken", "de uitgeverij"), ("schrijft een beoordeling in de krant", "de recensent"),
                     ("onderzoekt en onderwijst literatuur", "de literatuurwetenschap"), ("lezers raden er boeken aan", "sociale media")], "", W),
            ("waar", "Een literaire prijs verhoogt vaak de verkoop van een boek.", True),
            ("waar", "Een literaire prijs betekent dat alle recensenten het boek goed vinden.", False),
            ("open", "Zet in de juiste volgorde: recensie, manuscript, drukken, uitgeverij kiest.", "manuscript, uitgeverij kiest, drukken, recensie", 1),
        ]),
        dict(kop="Adaptaties", opdracht="", oefeningen=[
            ("kort", "Hoe wordt een ik-verteller in een film vaak getoond?", "met een voice-over", "150px"),
            ("kort", "Hoe heet een verhaal in beelden en tekst, als boek?", "een graphic novel", "150px"),
            ("waar", "Een adaptatie is altijd minder waardevol dan het boek.", False),
            ("waar", "Een maker mag in een adaptatie personages samenvoegen of het einde veranderen.", True),
            ("open", "Hoe versterken een verfilming en het literaire bedrijf elkaar?", "Bij een verfilming brengt de uitgeverij het boek vaak opnieuw uit, met een filmfoto op de kaft, en het boek verkoopt beter.", 2),
        ]),
    ]),
    "oefenbundel-" + EN_BOOST: oefen(BUNDELS_EN_BOOST, [
        dict(kop="Genres", opdracht="", oefeningen=[
            ("rij", [("sonnet", "poëzie, 14 regels"), ("limerick", "poëzie, 5 regels"), ("haiku", "poëzie, 3 regels"),
                     ("tragedy", "drama, loopt slecht af"), ("novella", "proza, korter dan a novel"), ("fable", "proza, dieren en een les")],
             "Welk hoofdgenre, en wat weet je erover?", "210px"),
            ("waar", "An opinion piece is fictie.", False),
            ("waar", "Een graphic novel analyseer je met dezelfde begrippen als een roman.", True),
        ]),
        dict(kop="Bouwstenen", opdracht="Geef het Engelse woord.", oefeningen=[
            ("rij", [("tijd en ruimte", "setting"), ("wat er gebeurt", "plot"), ("een onverwachte wending", "plot twist"),
                     ("waar het eigenlijk over gaat", "theme"), ("een versregel", "line"), ("een strofe", "stanza"), ("het refrein", "chorus")], "", W),
            ("kies", "'I opened the door and froze.' Wie vertelt?", ["a first-person narrator", "the author", "an antagonist"], 0),
        ]),
        dict(kop="Stijlfiguren", opdracht="Welke stijlfiguur?", oefeningen=[
            ("rij", [("Time is a thief.", "metafoor"), ("He ran like the wind.", "vergelijking"), ("The wind whispered.", "personificatie"),
                     ("I've told you a million times!", "overdrijving"), ("He passed away.", "eufemisme"),
                     ("Sally sells sea shells.", "alliteratie"), ("Go slow over the road.", "assonantie"),
                     ("Never, never, never give up.", "herhaling")], "", W),
            ("open", "Wat is het verschil tussen een metafoor en een vergelijking?", "Een vergelijking gebruikt like of as, een metafoor niet.", 1),
        ]),
        dict(kop="Rijm en zinsdelen", opdracht="", oefeningen=[
            ("rij", [("aabb", "gepaard rijm"), ("abab", "gekruist rijm"), ("abba", "omarmend rijm")], "Welk rijm?", W),
            ("kort", "'The cat sat on the mat.' Welk rijm?", "binnenrijm", "150px"),
            ("rij", [("She painted <u>the door</u>.", "direct object"), ("She gave <u>him</u> a book.", "indirect object"),
                     ("He waited <u>for the bus</u>.", "prepositional object"), ("She made him <u>angry</u>.", "object complement"),
                     ("She is <u>a teacher</u>.", "subject complement")], "Welk zinsdeel is onderstreept?", W),
            ("kort", "Welke woordsoort is <em>Ouch!</em>?", "een tussenwerpsel (interjection)", "150px"),
        ]),
    ]),
    "oefenbundel-" + EN_BEYOND: oefen(BUNDELS_EN_BEYOND, [
        dict(kop="Genres", opdracht="Welk genre?", oefeningen=[
            ("rij", [("een samenleving die helemaal misgelopen is", "dystopia"), ("een ideale samenleving", "utopia"),
                     ("fictie in een echte periode uit het verleden", "historical novel"), ("draken en tovenaars", "fantasy"),
                     ("robots en uitvindingen in de toekomst", "science fiction"), ("live voorgedragen in een wedstrijd", "slam poetry")], "", W),
            ("kies", "Waarvoor waarschuwt een dystopia meestal?", ["voor niets, ze is alleen ontspanning", "voor gevaren in de samenleving", "voor slecht weer"], 1),
        ]),
        dict(kop="Personages en vertellers", opdracht="", oefeningen=[
            ("waar", "De antagonist is altijd een slecht mens.", False),
            ("waar", "De antagonist kan ook de samenleving of de natuur zijn.", True),
            ("kort", "'She wondered if he had read the letter.' Welke verteller?", "een personele verteller", "170px"),
            ("open", "Wat bedoelen we met gelaagdheid? Geef een voorbeeld.", "Een tekst heeft meer dan één betekenislaag, zoals een fabel over een vos die koning wordt en die ook over macht bij mensen gaat.", 2),
        ]),
        dict(kop="Stijlfiguren", opdracht="Welke stijlfiguur?", oefeningen=[
            ("rij", [("Every day I wait. Every day I hope.", "anafoor"), ("Downing Street refused to comment.", "metonymie"),
                     ("Less is more.", "paradox"), ("Who wouldn't want to be happy?", "retorische vraag"),
                     ("I lost interest.", "woordspeling"), ("The pen is mightier than the sword.", "metonymie"),
                     ("We had to let him go.", "eufemisme"), ("Her eyes were stars.", "metafoor")], "", W),
            ("open", "Waarom gebruikt een spreker een retorische vraag?", "Om de luisteraar te laten meedenken en instemmen; er wordt geen echt antwoord verwacht.", 1),
        ]),
        dict(kop="Rijm en beleving", opdracht="", oefeningen=[
            ("rij", [("abab", "gekruist rijm"), ("abba", "omarmend rijm"), ("aabb", "gepaard rijm")], "Welk rijm?", W),
            ("kort", "Hoe heet het als een zin doorloopt over twee versregels?", "enjambement", "150px"),
            ("waar", "Je mag het oneens zijn met een recensent, als je je mening met de tekst onderbouwt.", True),
        ]),
    ]),
}
