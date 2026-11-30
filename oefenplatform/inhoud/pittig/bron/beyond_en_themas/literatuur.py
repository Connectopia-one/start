"""Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief — pittig (🌍 Beyond doorstroom, Engels).

Eigen speech, fragmenten, fabel en recensie, strikt binnen en3_literatuur:
genres (dystopie, utopie, historische roman, fantasy, science fiction, slam),
protagonist en antagonist, personele verteller, gelaagdheid, stijlfiguren
(anafoor, metonymie, paradox, retorische vraag, woordspeling), rijm en
literatuurbeleving. 'I must be cruel to be kind' komt uit Hamlet van
Shakespeare (publiek domein)."""
from .vormen import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus

SPEECH = ("Read the speech.\n\n"
          "We were told to wait. We were told to be quiet. We were told that our voices did not matter. "
          "But who decides which voices matter? Not the old men in grey suits. Not the screens that sell us dreams. "
          "We do. Today, this classroom becomes a parliament.")

FRAGMENT = ("Read the text.\n\n"
            "Tom checked his phone again. Still nothing from Sara. Had he said something wrong? "
            "He replayed their last conversation in his head, word by word. "
            "Outside, the rain kept falling, as if the whole city was waiting with him.")

FABEL = ("Read the fable.\n\n"
         "The animals of the forest chose the fox as their king, because he spoke better than anyone else. "
         "At first, he shared the berries fairly. But every winter, his pile grew bigger and the others grew thinner. "
         "When a young rabbit asked why, the fox smiled: 'Because I speak for all of you.'")

RECENSIE = ("Read the review.\n\n"
            "'The Silent Tower' is clever but cold. The world-building is brilliant: a city floating above the clouds, "
            "where memories can be bought and sold. Yet the protagonist remains a stranger to the reader; "
            "we never really feel her fear. Three stars.")

VRAGEN = [
    sorteer("Which genre is this?", ["dystopia", "utopia", "historical novel", "fantasy", "science fiction"],
            [("A girl lives in a city where cameras record every word she says.", "dystopia"),
             ("On a peaceful island, nobody is poor and everyone is equal.", "utopia"),
             ("A young soldier survives the Battle of Waterloo in 1815.", "historical novel"),
             ("A boy discovers that he can talk to dragons.", "fantasy"),
             ("A robot in the year 2300 wants to become human.", "science fiction")],
            "Kijk naar tijd, wereld en toon van elk verhaal."),
    casus(SPEECH, [
        keuze("'We were told ...' drie keer aan het begin is een [[*anafoor|alliteratie|paradox]].", "Herhaling aan het begin van de zinnen."),
        keuze("'But who decides which voices matter?' is een [[*retorische vraag|echte vraag|woordspeling]].",
              "De spreker geeft zelf het antwoord: 'We do.'"),
        mk("Waarvoor staan 'the old men in grey suits' hier?", ["de machthebbers", "echte grootvaders", "modeontwerpers", "leerkrachten"], 0,
           "Een metonymie: het pak staat voor wie de macht heeft."),
        tabel("Klopt dit over de speech?",
              [("'this classroom becomes a parliament' is een metafoor.", J),
               ("De spreker wil de luisteraars tot actie aanzetten.", J),
               ("De tekst is een kortverhaal met een personele verteller.", F)],
              "Het is een speech, met een appel aan de luisteraars."),
        open_("Welk denkkader stelt de spreker in vraag? Leg uit.",
              "Het idee dat jongeren moeten wachten en zwijgen tot volwassenen beslissen. De spreker vindt dat jongeren zelf mogen bepalen dat hun stem telt."),
    ]),
    sorteer("Welke stijlfiguur is dit?", ["anafoor", "metonymie", "paradox", "retorische vraag", "woordspeling"],
            [("I must be cruel to be kind.", "paradox"), ("Hollywood loves a happy ending.", "metonymie"),
             ("Why should we even care?", "retorische vraag"), ("The baker quit because he wasn't making enough dough.", "woordspeling"),
             ("No more lies. No more fear. No more silence.", "anafoor")],
            "Dough is zowel deeg als geld; Hollywood staat voor de filmindustrie."),
    tabel("Klopt dit over personages?",
          [("The protagonist is altijd een goed mens.", F), ("The antagonist kan ook de samenleving zijn.", J),
           ("Een nevenpersonage kan het verhaal een wending geven.", J), ("Een verhaal kan niet bestaan zonder antagonist.", F)],
          "Protagonist en antagonist zeggen iets over hun rol, niet over goed of slecht."),
    casus(FRAGMENT, [
        keuze("Dit fragment heeft een [[*personele verteller|ik-verteller|verteller in de jij-vorm]].", "Hij-vorm, en je kent enkel Toms gedachten."),
        tabel("Klopt dit over het fragment met Tom?",
              [("Je kent de gedachten van Tom.", J), ("Je weet wat Sara denkt.", F),
               ("'as if the whole city was waiting with him' is een vergelijking.", J)],
              "'As if' maakt er een vergelijking van."),
        mk("Wat doet de regen in het fragment?",
           ["hij versterkt Toms gevoel van wachten", "hij verklaart waarom Sara niet belt",
            "hij toont dat het verhaal in de zomer speelt", "hij is een flashback naar vroeger"], 0,
           "De omgeving weerspiegelt het gevoel van het personage."),
    ]),
    mk("Waarom kiest een schrijver voor een personele verteller in plaats van een ik-verteller?",
       ["je blijft dicht bij één personage, met wat afstand", "je kent de gedachten van alle personages",
        "het verhaal hoeft dan helemaal geen hoofdpersonage te hebben", "je kan het verhaal in de toekomst laten spelen"], 0,
       "Je kijkt mee met één personage, maar in de derde persoon."),
    koppel("Koppel het genre aan de uitleg.",
           [("slam poetry", "poëzie die je live voordraagt"), ("dystopia", "samenleving die misgelopen is"),
            ("historical novel", "fictie in een echte periode"), ("fantasy", "verhaal in een magische wereld")],
           ["een opiniestuk"], "Vier genres uit de lijst."),
    casus(FABEL, [
        mk("Waarom noem je deze fabel gelaagd?",
           ["ze gaat ook over macht bij mensen", "ze heeft veel moeilijke woorden", "ze bestaat uit korte alinea's", "ze is tegelijk in twee verschillende talen geschreven"], 0,
           "Onder het dierenverhaal ligt een tweede laag over leiders en macht."),
        tabel("Klopt dit over de fabel van de vos?",
              [("De vos is de antagonist voor de andere dieren.", J), ("De fabel is non-fictie.", F),
               ("De tekst kan kritiek geven op leiders die hun macht misbruiken.", J)],
              "De vos spreekt 'voor iedereen', maar zorgt vooral voor zichzelf."),
        open_("Welk denkkader stelt deze fabel in vraag?",
              "Het idee dat wie het mooist praat, ook de beste leider is. De fabel toont dat een goede spreker zijn macht kan misbruiken."),
    ]),
    tabel("Welk rijmschema hebben deze eindwoorden?",
          [("day / way / night / light", "aabb"), ("blue / tree / true / sea", "abab"), ("rain / song / long / again", "abba")],
          "Gepaard, gekruist en omarmend rijm.", ["aabb", "abab", "abba"]),
    keuze("In 'The fair hair of the mayor' rijmen woorden binnen één regel: dat heet [[*binnenrijm|eindrijm|gekruist rijm]].", "Fair, hair en mayor."),
    sorteer("Alliteratie of assonantie?", ["alliteratie", "assonantie"],
            [("big brown bear", "alliteratie"), ("the light of the fire is high", "assonantie"),
             ("silent snakes slide", "alliteratie"), ("lazy days and grey rain", "assonantie")],
            "Alliteratie herhaalt beginmedeklinkers, assonantie klinkerklanken."),
    open_("Schrijf een Engelse anafoor van drie zinnen over je toekomst.",
          "I will travel. I will learn. I will never stop asking questions."),
    tabel("Klopt dit over literatuurbeleving?",
          [("Je mag een boek slecht vinden als je het onderbouwt.", J), ("Fictie moet altijd precies de realiteit weergeven.", F),
           ("Je kan uitleggen waarom je het oneens bent met een recensent.", J), ("Een tekst uit een andere tijd kan niets zeggen over vandaag.", F)],
          "Je bespreekt relevantie, realiteit en denkkaders."),
    casus(RECENSIE, [
        keuze("Het besproken boek is waarschijnlijk [[*fantasy of science fiction|een historische roman|een opiniestuk]].",
              "Een stad boven de wolken waar je herinneringen kan kopen: een verzonnen wereld."),
        tabel("Wat vindt de recensent?",
              [("de wereld die de schrijver bouwt", "positief"), ("het hoofdpersonage", "negatief"), ("de originele ideeën", "positief")],
              "Clever but cold: sterk bedacht, maar je voelt niet mee.", ["positief", "negatief"]),
        mk("'clever but cold': welke klankfiguur hoor je?", ["alliteratie", "retorische vraag", "metonymie", "paradox"], 0,
           "Twee woorden met dezelfde beginmedeklinker."),
        open_("Ben je het eens met de recensent dat je met een hoofdpersonage moet kunnen meevoelen? Leg uit.",
              "Niet helemaal: een kil hoofdpersonage kan net passen bij een kille wereld. Maar zonder gevoel blijft een verhaal minder lang hangen."),
    ]),
    mk("'Downing Street refused to comment.' Wat zit hierin?", ["een metonymie", "een anafoor", "een paradox", "een woordspeling"], 0,
       "De straat staat voor de Britse regering."),
    keuze("'The more I learn, the less I know' is een [[*paradox|eufemisme|anafoor]].", "Tegenstrijdig, maar toch waar."),
    volgorde("Zet de stappen bij het analyseren van een gedicht in een logische volgorde.",
             ["het gedicht een paar keer lezen", "strofen en rijmschema bepalen", "stijlfiguren en hun effect zoeken", "het thema formuleren"],
             "Van het geheel naar de details, en dan terug naar de betekenis."),
    mk("Waarom gebruikt een slam poet vaak herhaling en alliteratie?",
       ["de tekst wordt gehoord, niet gelezen", "slam telt altijd veertien regels",
        "het publiek moet de tekst achteraf nog kopen", "er mag geen thema in zitten"], 0,
       "Klank en herhaling helpen een luisteraar om de tekst te volgen."),
    open_("Leg uit wat gelaagdheid is, met een voorbeeld uit een boek, film of lied dat je kent.",
          "Een tekst heeft meer dan één betekenislaag. Een tekenfilm over speelgoed gaat ook over opgroeien en afscheid nemen."),
]
