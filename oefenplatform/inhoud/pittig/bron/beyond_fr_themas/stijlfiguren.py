"""Literaire teksten analyseren: genres, stijlfiguren en vertelperspectief — pittig (🌍 Beyond doorstroom, Frans).

Eigen slamtekst, fragmenten, fabel en critique, strikt binnen fr_stijlfiguren:
genres (science-fiction, fantasy, roman historique, slam, rap, chanson),
protagonist en antagonist, personele verteller, gelaagdheid, stijlfiguren
(anaphore, métonymie, paradoxe, question rhétorique, jeu de mots), rijm en
literatuurbeleving. 'Si six scies scient six cyprès' is een traditioneel
tongbrekertje (publiek domein)."""
from .vormen import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus

SLAM = ("Lisez le texte de slam.\n\n"
        "On m'a dit de me taire.\n"
        "On m'a dit d'attendre.\n"
        "On m'a dit que mes mots ne valaient rien.\n"
        "Mais qui décide de la valeur des mots ?\n"
        "Pas les murs de la classe.\n"
        "Pas les écrans qui vendent des rêves.\n"
        "Moi. Toi. Nous.")

FRAGMENT = ("Lisez le texte.\n\n"
            "Inès relisait la lettre pour la troisième fois. Pourquoi son père ne lui avait-il jamais parlé de ce frère ? "
            "Elle sentait la colère monter, puis la peur. Dehors, la pluie frappait la fenêtre comme si quelqu'un voulait entrer.")

FABEL = ("Lisez la fable.\n\n"
         "Le renard devint roi de la forêt, parce qu'il parlait mieux que tous les autres. Au début, il partageait les fruits. "
         "Mais chaque hiver, sa réserve grandissait et les autres maigrissaient. "
         "Quand un jeune lapin demanda pourquoi, le renard sourit : « Parce que je parle pour vous tous. »")

CRITIQUE = ("Lisez la critique.\n\n"
            "« La ville sans nuit » est un roman étonnant. L'auteure imagine Paris en 2150, où le soleil ne se couche jamais. "
            "L'idée est brillante, mais le rythme est lent et les personnages secondaires restent flous. "
            "Une lecture qui fait réfléchir, malgré ses défauts.")

VRAGEN = [
    sorteer("Quel genre ?", ["science-fiction", "fantasy", "roman historique", "roman policier"],
            [("Un robot de l'an 2300 veut devenir humain.", "science-fiction"),
             ("Une jeune fille découvre qu'elle parle aux dragons.", "fantasy"),
             ("Un soldat survit à la bataille de Waterloo en 1815.", "roman historique"),
             ("Un inspecteur cherche le voleur d'un tableau.", "roman policier")],
            "Kijk naar de tijd, de wereld en het probleem in het verhaal."),
    casus(SLAM, [
        keuze("« On m'a dit » drie keer aan het begin is une [[*anaphore|allitération|métonymie]].", "Herhaling aan het begin van de verzen."),
        keuze("« Mais qui décide de la valeur des mots ? » is een [[*retorische vraag|echte vraag|woordspeling]].",
              "Het antwoord volgt meteen: Moi. Toi. Nous."),
        tabel("Klopt dit over de slamtekst?",
              [("« les écrans qui vendent des rêves » is een personificatie.", J),
               ("Le slam is bedoeld om luidop gebracht te worden.", J),
               ("Deze tekst is een roman historique.", F)],
              "Schermen die iets verkopen, doen iets menselijks."),
        open_("Welk denkkader stelt deze slam in vraag? Leg uit in het Nederlands.",
              "Het idee dat jongeren moeten zwijgen en dat hun woorden niets waard zijn. De slam zegt dat wij zelf bepalen wat onze woorden waard zijn."),
    ]),
    sorteer("Welke stijlfiguur is dit?", ["anaphore", "métonymie", "paradoxe", "question rhétorique", "jeu de mots"],
            [("Je sais seulement que je ne sais rien.", "paradoxe"), ("Il a lu tout Victor Hugo.", "métonymie"),
             ("Faut-il vraiment le dire ?", "question rhétorique"),
             ("Les poissons n'aiment pas l'école, mais ils adorent les bancs.", "jeu de mots"),
             ("Rien ne m'arrête. Rien ne me fait peur. Rien ne me fait taire.", "anaphore")],
            "Un banc is een schoolbank én een school vissen; 'Victor Hugo' staat voor zijn boeken."),
    tabel("Klopt dit over personages?",
          [("Le protagoniste is altijd een vriendelijk personage.", F), ("L'antagoniste kan ook een groep of de samenleving zijn.", J),
           ("Un personnage secondaire kan het verhaal doen kantelen.", J)],
          "De rol zegt niets over goed of slecht."),
    casus(FRAGMENT, [
        keuze("Dit fragment heeft een [[*personele verteller|ik-verteller|verteller in de jij-vorm]].", "Zij-vorm, en je kent enkel wat Inès denkt."),
        tabel("Klopt dit over het fragment met Inès?",
              [("Je kent de gedachten van Inès.", J), ("Je weet wat haar vader denkt.", F),
               ("« comme si quelqu'un voulait entrer » is een vergelijking.", J)],
              "'Comme si' maakt er een vergelijking van."),
        mk("Wat doet de regen in dit fragment?",
           ["hij versterkt de spanning", "hij verklaart het geheim", "hij toont dat het zomer is", "hij is een flashback"], 0,
           "De regen klopt alsof er iemand binnen wil: dat maakt het dreigend."),
        open_("Herschrijf de eerste zin met een ik-verteller.", "Je relisais la lettre pour la troisième fois."),
    ]),
    koppel("Koppel de tekstsoort aan de uitleg.",
           [("le slam", "poëzie die je live brengt"), ("le rap", "tekst op een ritme en een beat"),
            ("la chanson", "gezongen tekst met refrein"), ("le sonnet", "gedicht van veertien verzen")],
           ["un article de presse"], "Ook liedteksten zijn literaire teksten."),
    casus(FABEL, [
        mk("Waarom noem je deze fabel gelaagd?",
           ["ze gaat ook over macht bij mensen", "ze heeft veel moeilijke woorden", "ze telt veel korte alinea's", "ze bestaat tegelijk in twee verschillende talen"], 0,
           "Onder het dierenverhaal ligt een laag over leiders en macht."),
        tabel("Klopt dit over la fable du renard?",
              [("Le renard is de antagonist voor de andere dieren.", J), ("La fable is non-fictie.", F),
               ("De tekst geeft kritiek op leiders die hun macht misbruiken.", J)],
              "De vos 'spreekt voor iedereen', maar vult vooral zijn eigen voorraad."),
        open_("Wat zegt deze fabel over onze samenleving?",
              "Dat mooie woorden niet genoeg zijn: wie goed praat, is niet altijd eerlijk. Je moet leiders beoordelen op wat ze doen."),
    ]),
    tabel("Welk rijm hebben deze eindwoorden?",
          [("soleil / pareil / chanson / maison", "rimes plates"), ("lune / rêve / dune / trêve", "rimes croisées"),
           ("jour / nuit / bruit / amour", "rimes embrassées")],
          "aabb, abab en abba.", ["rimes plates", "rimes croisées", "rimes embrassées"]),
    keuze("« La nuit, la pluie luit sur la rue » heeft rijm binnen één vers: une [[*rime intérieure|rime plate|rime croisée]].",
          "Nuit, pluie en luit rijmen in hetzelfde vers."),
    sorteer("Allitération of assonance?", ["allitération", "assonance"],
            [("Si six scies scient six cyprès", "allitération"), ("le vent violent vole", "allitération"),
             ("une plume brune", "assonance"), ("Ah, la vague à l'âme", "assonance")],
            "Allitération herhaalt medeklinkers, assonance klinkers."),
    open_("Schrijf een Franse anafoor van drie zinnen over de vakantie.",
          "Je veux dormir. Je veux nager. Je veux tout oublier."),
    tabel("Klopt dit over literatuurbeleving?",
          [("Je mag een roman saai vinden, als je uitlegt waarom.", J), ("Fictie moet precies de werkelijkheid tonen.", F),
           ("Je kan het oneens zijn met une critique.", J), ("Een tekst uit 1850 zegt niets over vandaag.", F)],
          "Je bespreekt relevantie, realiteit en denkkaders."),
    casus(CRITIQUE, [
        keuze("Het genre van dit boek is [[*la science-fiction|le roman historique|le roman policier]].", "Parijs in 2150 waar de zon nooit ondergaat."),
        tabel("Wat vindt de recensent?",
              [("l'idée", "positief"), ("le rythme", "negatief"), ("les personnages secondaires", "negatief"), ("la réflexion", "positief")],
              "Brillant idee, maar traag en vaag.", ["positief", "negatief"]),
        open_("Zou jij dit boek lezen na deze critique? Onderbouw je antwoord.",
              "Ja, want het idee van een stad zonder nacht spreekt me aan, en een traag ritme stoort me minder als het boek doet nadenken."),
    ]),
    mk("« L'Élysée a réagi hier soir. » Wat zit hierin?", ["une métonymie", "une anaphore", "un paradoxe", "un jeu de mots"], 0,
       "Het paleis staat voor de Franse president."),
    keuze("« Plus je cours, moins j'avance » is un [[*paradoxe|euphémisme|jeu de mots]].", "Tegenstrijdig, maar toch herkenbaar."),
    volgorde("In welke volgorde analyseer je een chanson?",
             ["de tekst helemaal beluisteren of lezen", "refrein en strofen bekijken", "beelden en klankfiguren zoeken", "verwoorden wat de tekst met je doet"],
             "Van het geheel naar de details, en dan naar je eigen beleving."),
    mk("Waarom werkt een rappeur vaak met binnenrijm en woordspelingen?",
       ["de tekst moet klinken op het ritme", "rap mag geen eindrijm hebben",
        "het publiek leest de tekst stil op papier mee", "zo wordt de tekst een sonnet"], 0,
       "Klank en spel met woorden maken de tekst sterk op een beat."),
    keuze("« Il s'est éteint paisiblement » voor iemand die gestorven is, is un [[*euphémisme|paradoxe|jeu de mots]].",
          "Een zachtere manier om over de dood te spreken."),
    tabel("Klopt dit over de verteller?",
          [("Un narrateur personnel vertelt in de derde persoon.", J), ("Une narratrice is altijd de schrijfster zelf.", F),
           ("Bij een ik-verteller kan de lezer misleid worden.", J)],
          "De verteller is een stem in het verhaal, niet de auteur."),
    open_("Leg uit wat gelaagdheid is, met een voorbeeld uit een Franstalig lied, boek of film.",
          "Een tekst heeft meer dan één betekenislaag. Een fabel van La Fontaine over dieren gaat eigenlijk over mensen en macht."),
]
