# Aardrijkskundequiz Spark (1ste graad). Kim, 8 december 2026.
# Elke meerkeuzevraag: (onderdeel, vraag, [juist, fout, fout, fout], uitleg)
# Elke juist/fout-vraag: (onderdeel, uitspraak, True of False, uitleg)
TITEL = "Aardrijkskundequiz Spark"
KOP = "Klaar voor de aardrijkskundequiz?"
ONDERDELEN = [
    "Kaarten lezen", "Waar op aarde", "Lagen van het landschap", "Landschappen verschillen",
    "De aarde beweegt en slijt", "Weer", "Klimaatverandering", "De mens en het landschap",
    "Onderzoeken met kaarten", "Op het terrein",
]
VRAGEN = [
    (0, "Waar kijk je eerst als je wil weten waarover een kaart gaat?", ["naar de titel", "naar de schaal", "naar de windroos", "naar de rand van de kaart"], "De titel zegt waarover de kaart gaat. Daarna lees je de legende."),
    (0, "Wat is een hoogtelijn?", ["een lijn die punten van dezelfde hoogte verbindt", "een weg op een berg", "de grens van een land", "een lijn die de evenaar en de keerkringen aanduidt"], "Liggen hoogtelijnen dicht bij elkaar, dan is de helling steil."),
    (0, "Op elke kaart ligt het noorden bovenaan.", False, "Meestal wel, maar niet altijd. Kijk naar de noordpijl of de windroos."),
    (0, "Eén centimeter op een kaart met schaal 1 : 25 000 is in werkelijkheid ...", ["250 meter", "25 meter", "2,5 kilometer", "25 kilometer"], "25 000 cm is 250 m."),
    (0, "De afstand in vogelvlucht is korter dan de afstand langs de weg.", True, "In vogelvlucht meet je in een rechte lijn. Een weg maakt bochten."),

    (1, "Door welke plaats loopt de nulmeridiaan?", ["Greenwich, bij Londen", "Parijs", "Brussel", "door Parijs en verder naar het zuiden door Rome"], "De nulmeridiaan ligt op 0 graden lengte en loopt door Greenwich."),
    (1, "Welke lijnen liggen op ongeveer 23,5 graden noorder- en zuiderbreedte?", ["de keerkringen", "de poolcirkels", "de evenaar en de nulmeridiaan", "de meridianen"], "De Kreeftskeerkring ligt in het noorden, de Steenbokskeerkring in het zuiden."),
    (1, "De geografische breedte kan oplopen tot 180 graden.", False, "De breedte gaat van 0 graden aan de evenaar tot 90 graden aan de polen. De lengte gaat tot 180 graden."),
    (1, "Welk werelddeel wordt door de evenaar doorsneden?", ["Afrika", "Europa", "Antarctica", "Noord-Amerika"], "De evenaar loopt door Afrika, Zuid-Amerika en een deel van Azië en Oceanië."),
    (1, "Een boek vol kaarten heet een atlas.", True, "In een atlas vind je kaarten van landen, werelddelen en thema's zoals klimaat."),

    (2, "Wat bedoelen we met het reliëf van een gebied?", ["de hoogteverschillen en de vormen van het land", "het weer en het klimaat van een gebied over een heel jaar", "de planten die er groeien", "de gebouwen en wegen"], "Vlakte, heuvel, plateau en gebergte zijn vormen van reliëf."),
    (2, "Welke bodemsoort houdt het water het langst vast?", ["klei", "zand", "grind", "kiezel"], "Kleideeltjes zijn heel fijn en zitten dicht op elkaar. Water zakt er moeilijk door."),
    (2, "Wat is akkerbouw?", ["gewassen telen op grote velden, zoals tarwe of maïs", "dieren houden voor melk", "groenten en bloemen kweken in serres en kleine tuinen", "bossen aanplanten"], "Dieren houden voor vlees, melk of eieren heet veeteelt."),
    (2, "In de Kempen ligt vooral een zandbodem.", True, "Zand is arm en droog. Daarom vind je er veel bos en heide."),
    (2, "Wat zijn nutsvoorzieningen?", ["water, elektriciteit, gas en riolering", "winkels en restaurants", "parken en speelpleinen", "scholen, ziekenhuizen en andere openbare gebouwen"], "Nutsvoorzieningen zorgen ervoor dat huizen water, energie en afvoer hebben."),

    (3, "Hoe heet het hoogste punt van België?", ["het Signaal van Botrange", "de Kemmelberg", "de Muur van Geraardsbergen", "de Mont des Arts"], "Het ligt op het Plateau van de Hoge Venen, op 694 meter."),
    (3, "In welke klimaatzone ligt België?", ["de gematigde zone", "de tropische zone", "de koude zone", "de woestijnzone"], "België heeft een gematigd zeeklimaat: zachte winters en koele zomers."),
    (3, "België is een van de dunstbevolkte landen van Europa.", False, "België is net een van de dichtstbevolkte landen van Europa."),
    (3, "Wat is de taiga?", ["een groot naaldbos in het koude noorden", "een woestijn in Afrika", "een tropisch regenwoud", "een droge grasvlakte in het zuiden van Zuid-Amerika"], "De taiga ligt onder meer in Rusland, Scandinavië en Canada."),
    (3, "Hoe hoger je een gebergte in klimt, hoe minder er groeit.", True, "Hogerop wordt het kouder en waait het harder. Bovenaan groeien enkel nog mossen en lage planten."),

    (4, "Wat is het verschil tussen magma en lava?", ["magma zit onder de grond, lava is magma dat aan de oppervlakte komt", "lava is kouder dan steen", "magma komt enkel uit zee", "er is geen verschil"], "Zodra het gesmolten gesteente boven de grond stroomt, noemen we het lava."),
    (4, "Welke stad werd in het jaar 79 bedolven door de Vesuvius?", ["Pompeï", "Rome", "Athene", "Napels"], "De as van de Vesuvius bedolf Pompeï. Daardoor bleef de stad goed bewaard."),
    (4, "In België komen af en toe lichte aardbevingen voor.", True, "Ze zijn meestal licht. Soms voel je ze, bijvoorbeeld in Limburg of rond Luik."),
    (4, "Een heuvel van zand die door de wind is opgewaaid, noem je ...", ["een duin", "een terril", "een delta", "een krater"], "Aan onze kust liggen duinen. Ze beschermen het land tegen de zee."),
    (4, "Een rivier zet het meeste materiaal af waar ze het snelst stroomt.", False, "Een rivier zet materiaal af waar ze trager stroomt, bijvoorbeeld in een bocht of aan de monding."),

    (5, "In welke eenheid wordt de luchtdruk uitgedrukt?", ["hectopascal", "graden Celsius", "millimeter", "kilometer per uur"], "Luchtdruk meet je met een barometer, in hectopascal (hPa)."),
    (5, "Er is 12 millimeter regen gevallen. Hoeveel liter is dat op één vierkante meter?", ["12 liter", "1,2 liter", "120 liter", "0,12 liter"], "1 millimeter neerslag is 1 liter water per vierkante meter."),
    (5, "De barometer daalt sterk. Wat mag je verwachten?", ["slecht weer, met wind en regen", "zonnig en droog weer", "vriesweer met heldere lucht", "niets, de barometer zegt niets over het weer"], "Lage luchtdruk brengt meestal wolken, wind en regen."),
    (5, "Verharde oppervlakken zoals parkings vergroten de kans op wateroverlast.", True, "Regenwater kan niet in de grond zakken en stroomt meteen weg naar de riolering."),
    (5, "Een tornado bestrijkt een veel breder gebied dan een orkaan.", False, "Een orkaan is honderden kilometers breed. Een tornado is veel kleiner, maar heel hevig."),

    (6, "Welk gas draagt het meest bij aan het versterkte broeikaseffect?", ["koolstofdioxide", "zuurstof", "stikstof", "waterstofgas"], "Koolstofdioxide komt vrij bij het verbranden van steenkool, olie en gas."),
    (6, "Zonder broeikaseffect zou het op aarde gemiddeld ver onder nul zijn.", True, "Het natuurlijke broeikaseffect houdt de aarde warm. Het probleem is het extra broeikaseffect door de mens."),
    (6, "Steenkool, aardolie en aardgas noemen we samen ...", ["fossiele brandstoffen", "hernieuwbare energiebronnen", "broeikasgassen", "grondwater"], "Ze ontstonden uit resten van planten en dieren van miljoenen jaren geleden."),
    (6, "Als al het drijvende zee-ijs rond de noordpool smelt, stijgt de zeespiegel daardoor sterk.", False, "Drijvend ijs verdringt al evenveel water als het weegt. Smeltend landijs, zoals gletsjers, doet de zeespiegel wel stijgen."),
    (6, "Zich aanpassen aan een klimaat dat al veranderd is, noemt men ...", ["adaptatie", "mitigatie", "erosie", "irrigatie"], "Een hogere dijk bouwen is adaptatie. Minder uitstoten noemt men mitigatie."),

    (7, "Hoe heet de kunstmatige heuvel van afvalgesteente naast een oude steenkoolmijn?", ["een terril", "een duin", "een dijk", "een plateau"], "In Limburg en Wallonië zie je nog veel terrils."),
    (7, "Het bedekken van grond met beton, asfalt of tegels noemt men ...", ["verharding", "ontharding", "ontginning", "irrigatie"], "Ontharding is het omgekeerde: verharding weghalen zodat water weer in de grond kan."),
    (7, "Wat is irrigatie?", ["akkers kunstmatig water geven", "bossen kappen om er akkers en weiden van te maken", "een wijk bouwen", "afval verwerken"], "In droge gebieden is irrigatie nodig om gewassen te laten groeien."),
    (7, "Landbouw verandert het landschap niet, want landbouw hoort bij de natuur.", False, "Akkers, weiden en serres zijn door de mens aangelegd. Landbouw verandert het landschap sterk."),
    (7, "Waarom staan windmolens vaak aan de kust of op open vlakten?", ["daar waait het hard en zonder hindernissen", "daar wonen de meeste mensen die de stroom nodig hebben", "daar is de grond het goedkoopst", "daar schijnt de zon het meest"], "Gebouwen en bossen remmen de wind af. Aan zee en op open vlakten waait het sterker."),

    (8, "Een luchtfoto van vroeger naast een van nu leggen, noemt men ...", ["beelden vergelijken over de tijd", "een legende maken", "een transect tekenen", "een hypothese toetsen"], "Zo zie je wat er in een gebied veranderd is."),
    (8, "Waarvoor heb je de legende van een kaartlaag nodig?", ["om te weten wat de kleuren en tekens betekenen", "om de schaal te berekenen", "om de kaart te draaien", "om de kaart op de juiste grootte af te drukken"], "Zonder legende weet je niet wat een kleur of een teken voorstelt."),
    (8, "Je moet bij een kaartlaag altijd kijken van wanneer ze dateert.", True, "Een oude kaartlaag toont misschien niet meer hoe het er vandaag uitziet."),
    (8, "In welke volgorde verloopt een geografisch onderzoek?", ["vraag, hypothese, gegevens verzamelen, besluit", "besluit, vraag, gegevens, hypothese", "gegevens, besluit, vraag, hypothese", "hypothese, besluit, vraag, gegevens"], "Je begint met een vraag en een verwachting, verzamelt gegevens en trekt dan een besluit."),
    (8, "Een hypothese die weerlegd wordt, maakt het onderzoek waardeloos.", False, "Ook dan leer je iets. Je weet nu dat je verwachting niet klopte."),

    (9, "Wat doe je als eerste ter plaatse bij een terreinonderzoek?", ["je oriënteert je: waar is het noorden?", "je graaft meteen een put", "je schrijft het besluit", "je gaat naar huis"], "Eerst bepaal je waar je bent en in welke richting je kijkt."),
    (9, "In welke richting staat de zon rond de middag bij ons?", ["in het zuiden", "in het noorden", "in het oosten", "in het westen"], "De zon komt op in het oosten, staat 's middags in het zuiden en gaat onder in het westen."),
    (9, "Je rolt vochtige grond tot een dun draadje en het blijft heel. Waarop wijst dat?", ["op klei", "op zand", "op grind", "op veen"], "Klei is plakkerig en kneedbaar. Zand valt uit elkaar."),
    (9, "Je mag op het terrein zomaar overal een put graven.", False, "Je vraagt eerst toestemming aan de eigenaar, en je laat alles achter zoals je het vond."),
    (9, "Een satellietnavigatiesysteem werkt overal even goed, ook in een gebouw.", False, "In een gebouw of onder dicht bladerdek komt het signaal van de satellieten slecht door."),
]
