# -*- coding: utf-8 -*-
"""Prentvragen bij Duits in Spark (Kim 29/11/2026: "moeten hier ook afbeeldingen bij,
gebruik ze van het archief"). Alle prenten komen uit het bestaande archief van
Ready en Launchpad (eigen beeld Connectopia, gemaakt met een beeldgenerator; de
vlaggen zijn zelf getekend). Per hoofdstuk drie of vier vragen, achteraan.
De prent verklapt het antwoord niet: je moet het Duitse woord zelf kennen."""
from _b import mk

R = "/examenvormen/ready/"
L = "/examenvormen/launchpad/"


def P(pad, v):
    v["afbeelding_url"] = pad
    return v


PRENT = {
    "s01_hallo": [
        P(R + "fr-hallo.webp", mk("Twee vrienden zien elkaar 's morgens op de speelplaats. Wat zeggen ze?", ["Guten Morgen!", "Gute Nacht!", "Tschüss!", "Danke schön!"], 0,
          "'s Morgens zeg je Guten Morgen. Gute Nacht zeg je voor je gaat slapen.")),
        P(R + "fr-dag-zwaaien.webp", mk("Na school gaat de jongen naar huis en hij zwaait. Wat zegt hij?", ["Tschüss!", "Hallo!", "Guten Tag!", "Bitte!"], 0,
          "Tschüss zeg je als je weggaat, tegen vrienden. Tegen een volwassene zeg je Auf Wiedersehen.")),
        P(R + "fr-voorstellen.webp", mk("De jongen stelt zich voor aan de klas. Wat zegt hij?", ["Ich heiße Tim.", "Ich habe Tim.", "Du heißt Tim.", "Er heißt Tim."], 0,
          "Ich heiße Tim: ik heet Tim. Du heißt is jij heet, er heißt is hij heet.")),
        P(R + "fr-blij.webp", mk("Iemand vraagt aan de jongen: Wie geht's? Wat antwoordt hij?", ["Gut, danke!", "Schlecht.", "Nicht so gut.", "Ich bin krank."], 0,
          "Hij lacht en steekt zijn duim op: Gut, danke! Het gaat goed, dank je.")),
    ],
    "s02_zahlen": [
        P(L + "klok-7-00.webp", mk("Wie spät ist es?", ["Es ist sieben Uhr.", "Es ist acht Uhr.", "Es ist halb sieben.", "Es ist elf Uhr."], 0,
          "De kleine wijzer staat op 7 en de grote op 12: sieben Uhr, zeven uur.")),
        P(L + "klok-9-30.webp", mk("Hoe laat is het op de klok? Kies het Duits.", ["Es ist halb zehn.", "Es ist halb neun.", "Es ist neun Uhr.", "Es ist zehn Uhr."], 0,
          "Het is half tien. Net zoals in het Nederlands zeg je halb zehn: een half uur vóór tien.")),
        P(R + "fr-tel-appels-4.webp", mk("Wie viele Äpfel siehst du?", ["vier", "fünf", "drei", "vierzehn"], 0,
          "Er liggen vier appels: vier Äpfel. Vierzehn is 14.")),
        P(L + "tot20-ballonnen-7.webp", mk("Tel de ballonnen. Hoeveel zijn het in het Duits?", ["sieben", "siebzehn", "sechs", "acht"], 0,
          "Het zijn er zeven: sieben. Siebzehn is 17.")),
    ],
    "s03_familie": [
        P(L + "samen-gezin.webp", mk("Dit is een gezin. Hoeveel kinderen zie je? Kies het Duits.", ["zwei Kinder", "drei Kinder", "ein Kind", "vier Kinder"], 0,
          "Je ziet een jongen en een meisje: zwei Kinder. In het meervoud is het die Kinder.")),
        P(L + "lezen-kat.webp", mk("Welches Tier ist das?", ["die Katze", "der Hund", "das Pferd", "der Vogel"], 0,
          "Dit is een kat: die Katze. Het is een die-woord.")),
        P(L + "zin-hond-blaft.webp", mk("Wat is het Duitse woord voor dit dier, met lidwoord?", ["der Hund", "die Hund", "das Hund", "der Katze"], 0,
          "Der Hund: de hond. Hund is een der-woord.")),
        P(L + "samen-verjaardag.webp", mk("Je zus is jarig. Wat zeg je tegen haar?", ["Alles Gute zum Geburtstag!", "Guten Appetit und gute Nacht!", "Herzlich willkommen in Hasselt!", "Viel Glück bei der Prüfung!"], 0,
          "Alles Gute zum Geburtstag: gelukkige verjaardag. Der Geburtstag is de verjaardag.")),
    ],
    "s04_schule": [
        P(R + "fr-schaar.webp", mk("Was ist das?", ["die Schere", "das Lineal", "der Kuli", "das Heft"], 0,
          "Dit is een schaar: die Schere.")),
        P(R + "fr-boekentas.webp", mk("Wat is het Duitse woord voor wat je ziet?", ["die Schultasche", "das Mäppchen", "der Radiergummi", "das Buch"], 0,
          "Een boekentas is die Schultasche: een tas voor school. Das Mäppchen is de pennenzak.")),
        P(R + "fr-gom.webp", mk("Hoe heet dit in het Duits?", ["der Radiergummi", "der Bleistift", "die Schere", "das Lineal"], 0,
          "Een gom is der Radiergummi. Radieren is uitgommen.")),
        P(R + "fr-juf.webp", mk("Wie is dit? Kies het Duits.", ["die Lehrerin", "der Lehrer", "die Schwester", "die Mutter"], 0,
          "Een lerares is die Lehrerin. Een leraar is der Lehrer.")),
    ],
    "s05_tag": [
        P(R + "fr-opstaan.webp", mk("Het is zeven uur 's morgens. Wat doet de jongen?", ["Er steht auf.", "Er schläft.", "Er isst.", "Er liest."], 0,
          "Hij komt net uit bed: er steht auf, hij staat op. Aufstehen splitst: er steht ... auf.")),
        P(R + "fr-ontbijt.webp", mk("Welche Mahlzeit ist das?", ["das Frühstück", "das Abendessen", "das Mittagessen", "der Nachtisch"], 0,
          "Brood, eitje, fruitsap en granen: dat is het ontbijt, das Frühstück.")),
        P(L + "verkeer-fietser.webp", mk("Lukas gaat zo elke dag naar school. Hoe zeg je dat?", ["mit dem Fahrrad", "mit dem Bus", "mit dem Auto", "zu Fuß"], 0,
          "Hij fietst: mit dem Fahrrad. Zu Fuß is te voet.")),
        P(L + "lichaam-slapen.webp", mk("Het is negen uur 's avonds. Kies de zin die bij de prent past.", ["Er schläft.", "Er spielt.", "Er duscht.", "Er liest."], 0,
          "De jongen ligt in bed en slaapt: er schläft. Schlafen krijgt bij er een ä.")),
    ],
    "s06_essen": [
        P(R + "fr-lekker.webp", mk("De jongen proeft de spaghetti. Wat zegt hij?", ["Lecker!", "Igitt!", "Durst!", "Schade!"], 0,
          "Hij vindt het lekker: Lecker! Igitt betekent bah of vies.")),
        P(R + "fr-vies.webp", mk("De jongen lust de spruitjes niet. Wat zegt hij?", ["Das mag ich nicht.", "Das ist lecker.", "Ich habe Hunger.", "Das möchte ich."], 0,
          "Das mag ich nicht: dat lust ik niet. Mögen is lusten of graag hebben.")),
        P(L + "spel-ijsje.webp", mk("Was ist das?", ["das Eis", "das Ei", "der Käse", "die Wurst"], 0,
          "Een ijsje is das Eis. Pas op: das Ei is een ei.")),
        P(L + "vormen-pizza.webp", mk("Je wilt dit bestellen in een café. Wat zeg je?", ["Eine Pizza, bitte.", "Ein Wasser, bitte.", "Einen Kuchen, bitte.", "Pommes, bitte."], 0,
          "Die Pizza is een die-woord: eine Pizza, bitte.")),
    ],
    "s07_hobbys": [
        P(L + "verhaal-lezen.webp", mk("Was macht der Junge gern?", ["Er liest gern.", "Er schwimmt gern.", "Er tanzt gern.", "Er reitet gern."], 0,
          "Hij zit met een boek in de zetel: er liest gern, hij leest graag.")),
        P(L + "verkeer-fietser.webp", mk("Welke hobby zie je? Kies de juiste zin.", ["Er fährt Rad.", "Er schwimmt.", "Er reitet.", "Er spielt Gitarre."], 0,
          "Rad fahren is fietsen. Fahren krijgt bij er een ä: er fährt.")),
        P(L + "seizoen-wind.webp", mk("De jongen laat een vlieger op. Wat zegt hij?", ["Das macht Spaß!", "Das ist langweilig.", "Ich habe keine Zeit.", "Ich bin müde."], 0,
          "Hij lacht: Das macht Spaß! Dat is leuk. Langweilig is saai.")),
        P(L + "lezen-bal.webp", mk("Hoe heet dit in het Duits?", ["der Ball", "das Buch", "der Hund", "die Lampe"], 0,
          "Der Ball: de bal. Ball spielen is met de bal spelen.")),
    ],
    "s08_wohnen": [
        P(R + "fr-bed.webp", mk("Was ist das?", ["das Bett", "der Tisch", "der Stuhl", "die Tür"], 0,
          "Dit is een bed: das Bett.")),
        P(R + "fr-lamp.webp", mk("Wat is het Duitse woord voor wat je ziet?", ["die Lampe", "das Fenster", "der Schrank", "das Sofa"], 0,
          "Die Lampe: de lamp. Een bureaulamp is eine Schreibtischlampe.")),
        P(R + "fr-raam.webp", mk("Hoe heet dit in het Duits?", ["das Fenster", "die Tür", "die Wand", "der Garten"], 0,
          "Das Fenster: het raam. Die Tür is de deur.")),
        P(R + "fr-tafel.webp", mk("Was steht auf dem Tisch?", ["Blumen", "ein Bett", "eine Katze", "ein Hund"], 0,
          "Op de tafel staan bloemen in een vaas: Blumen. Auf dem Tisch: op de tafel.")),
    ],
    "s09_kleidung": [
        P(L + "seizoen-regen.webp", mk("Wie ist das Wetter?", ["Es regnet.", "Es schneit.", "Die Sonne scheint.", "Es ist heiß."], 0,
          "Er vallen druppels uit de grijze wolken: es regnet, het regent.")),
        P(L + "seizoen-sneeuw.webp", mk("Welche Jahreszeit ist das?", ["der Winter", "der Sommer", "der Frühling", "der Herbst"], 0,
          "Sneeuw en een sneeuwman: der Winter.")),
        P(L + "seizoen-wind.webp", mk("Waarom vliegt de vlieger zo goed? Kies het Duits.", ["Es ist windig.", "Es schneit.", "Es ist neblig.", "Es regnet."], 0,
          "Er staat veel wind: es ist windig.")),
        P(L + "seizoen-plas.webp", mk("Wat draagt het kind aan zijn voeten?", ["Gummistiefel", "Sandalen", "Socken", "Hausschuhe"], 0,
          "Rode regenlaarzen: Gummistiefel. Zo kan je in plassen springen.")),
    ],
    "s10_laender": [
        P(R + "belgie-vlag-de.svg", mk("Van welk land is deze vlag?", ["Deutschland", "Österreich", "Belgien", "die Schweiz"], 0,
          "Zwart, rood en geel: de vlag van Duitsland, Deutschland. De vlag van België is zwart, geel en rood, en staat rechtop.")),
        P(R + "belgie-vlag-be.svg", mk("Lukas uit Eupen toont de vlag van zijn land. Welk land is het?", ["Belgien", "Deutschland", "Österreich", "Italien"], 0,
          "Zwart, geel en rood, rechtop: de vlag van België, Belgien. Eupen ligt in België.")),
        P(L + "lezen-trein.webp", mk("Vul aan: Im Sommer fahren wir mit dem ___ zu Oma.", ["Zug", "Bus", "Auto", "Schiff"], 0,
          "Op de prent zie je een trein: der Zug. Mit dem Zug: met de trein.")),
    ],
}
