"""Literaire teksten analyseren: genres en stijlfiguren — pittig (🚀 Boost doorstroom, Engels).

Eigen gedichten en tekstjes, strikt binnen en_literatuur: genres, bouwstenen
van een verhaal, stijlfiguren, rijm en de zinsdelen. 'Sally sells sea shells'
is een traditioneel tongbrekertje (publiek domein)."""
from .vormen import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus

GEDICHT = ("Read the poem.\n\n"
           "The Old Bike\n\n"
           "My rusty red bike sleeps by the wall,\n"
           "its silver bell no longer calls.\n"
           "It carried me through rain and sun,\n"
           "through every race I never won.\n\n"
           "Now dust lies on its tired seat,\n"
           "like snow that never knew the street.\n"
           "But when I touch its rusty frame,\n"
           "my childhood whispers out my name.")

VERHAAL = ("Read the text.\n\n"
           "Mia stared at the empty classroom. Ten years earlier, she had sat in the third row, too shy to speak. "
           "Now she was the new teacher. She took a deep breath, but her hands were shaking. "
           "Then the door opened, and the first pupil walked in: a small boy who looked exactly as frightened as she felt.")

STROFE = ("Read the stanza.\n\n"
          "The morning light is soft and grey,\n"
          "the city slowly starts to wake,\n"
          "the buses roll along their way,\n"
          "and all the sleepy windows shake.")

VRAGEN = [
    casus(GEDICHT, [
        keuze("The poem has [[*two|three|four]] stanzas.", "Twee strofen van vier regels."),
        keuze("Het rijmschema van elke strofe is [[*aabb|abab|abba]]: gepaard rijm.", "Sun en won, seat en street, frame en name rijmen telkens per twee."),
        sorteer("Welke stijlfiguur zit in dit stukje?", ["personificatie", "vergelijking", "alliteratie"],
                [("rusty red", "alliteratie"), ("its silver bell no longer calls", "personificatie"),
                 ("like snow that never knew the street", "vergelijking"), ("my childhood whispers out my name", "personificatie")],
                "Een bel die roept en een jeugd die fluistert: dingen doen iets menselijks."),
        mk("Wat is het thema van het gedicht?",
           ["herinneringen aan je kindertijd", "de prijs van een nieuwe fiets", "een wielerwedstrijd in de regen", "het weer in de winter"], 0,
           "De oude fiets roept de jeugd van de ik-figuur op."),
        tabel("Klopt dit over het gedicht?",
              [("De ik-figuur heeft elke wedstrijd gewonnen.", F), ("De fiets wordt beschreven alsof hij leeft.", J),
               ("Het gedicht bestaat uit strofen van vier regels.", J)],
              "'every race I never won': hij won er geen enkele."),
        open_("Leg uit waarom de dichter de fiets laat 'slapen'.",
              "Het is een personificatie: de fiets wordt niet meer gebruikt en staat stil, alsof hij slaapt. Zo voelt de fiets als een oude vriend."),
    ]),
    sorteer("Proza, poëzie of drama?", ["proza", "poëzie", "drama"],
            [("a novel", "proza"), ("a fable", "proza"), ("a sonnet", "poëzie"), ("a limerick", "poëzie"),
             ("a tragedy", "drama"), ("a comedy", "drama"), ("a ballad", "poëzie"), ("a graphic novel", "proza")],
            "Drama is toneel, poëzie staat in verzen, proza is verhalende tekst."),
    tabel("Fictie of non-fictie?",
          [("a fairy tale", "fictie"), ("an opinion piece", "non-fictie"), ("a detective story", "fictie"), ("a newspaper report", "non-fictie")],
          "Fictie is verzonnen.", ["fictie", "non-fictie"]),
    koppel("Koppel het Engelse begrip aan de betekenis.",
           [("setting", "tijd en ruimte"), ("plot", "verhaallijn"), ("theme", "waar het om draait"), ("character", "personage")],
           ["rijmschema"], "Vier bouwstenen van een verhaal."),
    casus(VERHAAL, [
        keuze("'Ten years earlier, she had sat in the third row' is een [[*flashback|flashforward|refrein]].",
              "Het verhaal gaat even terug in de tijd."),
        mk("Welk contrast valt op?",
           ["vroeger verlegen leerling, nu leerkracht", "eerst een rijke, dan een arme leerling",
            "eerst een warme zomer, dan een koude winter", "eerst een oude school, dan een nieuw gebouw"], 0,
           "Mia staat nu aan de andere kant van de klas."),
        keuze("Het verhaal wordt verteld door een [[*hij/zij-verteller|ik-verteller|jij-verteller]].", "'She', niet 'I'."),
        mk("Wat is de wending op het einde?",
           ["de eerste leerling is net zo bang als Mia", "Mia besluit toch geen leerkracht te worden",
            "de klas blijft de hele dag leeg", "Mia herkent haar oude leerkracht"], 0,
           "De bange leerkracht ziet zichzelf terug in een bange leerling."),
    ]),
    sorteer("Welke stijlfiguur is dit?", ["metafoor", "vergelijking", "eufemisme", "overdrijving"],
            [("Life is a rollercoaster.", "metafoor"), ("She sings like an angel.", "vergelijking"), ("He is between jobs.", "eufemisme"),
             ("This bag weighs a ton!", "overdrijving"), ("Her smile was pure sunshine.", "metafoor")],
            "'Like' of 'as' wijst op een vergelijking."),
    tabel("Klopt dit over de stijlfiguren?",
          [("'As busy as a bee' is een vergelijking.", J), ("'He passed away' is een overdrijving.", F),
           ("Bij assonantie herhaal je een klinkerklank.", J), ("Een enjambement is een soort rijmschema.", F)],
          "'Passed away' is een eufemisme voor sterven."),
    keuze("'Sally sells sea shells' is een voorbeeld van [[*alliteratie|assonantie|eufemisme]].", "De s keert telkens terug."),
    keuze("Een strofe waarin regel 1 en 4 rijmen, en regel 2 en 3, heeft [[*omarmend rijm|gekruist rijm|gepaard rijm]].",
          "Het schema abba."),
    casus(STROFE, [
        keuze("Het rijm in deze strofe is [[*gekruist|gepaard|omarmend]] rijm.", "Grey en way, wake en shake: abab."),
        tabel("Klopt dit over de strofe?",
              [("'the city slowly starts to wake' is een personificatie.", J), ("Er staat in deze strofe geen enkel eindrijm.", F),
               ("Grey en way vormen eindrijm.", J)],
              "Een stad die wakker wordt, doet iets menselijks."),
    ]),
    sorteer("Welke functie heeft het deel tussen haakjes?",
            ["lijdend voorwerp", "bepaling van gesteldheid", "naamwoordelijk deel van het gezegde", "voorzetselvoorwerp", "bijwoordelijke bepaling"],
            [("She painted [the door].", "lijdend voorwerp"), ("She painted the door [green].", "bepaling van gesteldheid"),
             ("He became [a doctor].", "naamwoordelijk deel van het gezegde"), ("They talked [about the film].", "voorzetselvoorwerp"),
             ("[Last week] we moved.", "bijwoordelijke bepaling")],
            "Object, object complement, subject complement, prepositional object en adverbial."),
    koppel("Koppel het woord aan de woordsoort.",
           [("Wow!", "interjection"), ("quickly", "adverb"), ("and", "conjunction"), ("under", "preposition")],
           ["article"], "Tussenwerpsel, bijwoord, voegwoord en voorzetsel."),
    mk("'They named the puppy Max.' Welke functie heeft 'Max'?",
       ["bepaling van gesteldheid", "lijdend voorwerp", "naamwoordelijk deel van het gezegde", "meewerkend voorwerp"], 0,
       "'Max' zegt iets over 'the puppy' door de handeling: object complement."),
    volgorde("Zet de delen van een klassieke verhaallijn in de juiste volgorde.",
             ["je leert de personages en de setting kennen", "er ontstaat een probleem", "de spanning stijgt tot een wending", "het verhaal loopt af"],
             "De plot loopt van begin over een wending naar een einde."),
    open_("Schrijf een Engelse zin met een personificatie over het weer.",
          "The angry wind knocked on every door in the street."),
    mk("Waarom laat een schrijver een spannend verhaal vertellen door een ik-verteller?",
       ["je weet niet meer dan de verteller", "je kent de gedachten van iedereen",
        "je kan het verhaal sneller uitlezen", "je hoort het einde al aan het begin"], 0,
       "De lezer zit in het hoofd van één personage en moet mee raden."),
    tabel("Klopt dit over poëzie?",
          [("A stanza is een groep versregels.", J), ("A chorus komt maar één keer voor in een lied.", F),
           ("Een limerick heeft vijf regels.", J), ("Een sonnet heeft twaalf regels.", F)],
          "Een sonnet telt veertien regels; het refrein keert terug."),
    sleep("A [[tragedy]] ends badly, a [[comedy]] ends well, and a [[fable]] teaches a lesson with animals.",
          ["sonnet", "novella"], "Drie genres met elk een eigen herkenningsteken."),
    mk("Een schrijver zet een dapper en een laf personage naast elkaar. Wat is het effect?",
       ["beide worden sterker zichtbaar", "het verhaal krijgt een vast rijmschema",
        "de lezer kent meteen het einde", "de tijd en plaats worden duidelijker"], 0,
       "Contrast laat verschillen opvallen."),
    keuze("Een zin die na elke strofe van een lied terugkomt, heet [[*the chorus|the stanza|the plot]].", "Ook wel refrain."),
    open_("Leg in het Nederlands uit wat het verschil is tussen plot en theme, met een voorbeeld uit een boek of film die je kent.",
          "De plot is wat er gebeurt: in een film zoekt een meisje haar verdwenen hond. Het thema is waar het eigenlijk over gaat: vriendschap en niet opgeven."),
]
