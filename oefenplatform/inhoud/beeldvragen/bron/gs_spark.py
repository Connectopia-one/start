"""Beelden bij gewone vragen: geschiedenis Spark.

Eigen beelden van Connectopia, gemaakt met AI (Kim, 29/11), volgens de lijst
"Beelden voor Spark". Originelen in de projectmap
beelden-gewone-hoofdstukken/eigen-beelden/spark; bron in ../fotobronnen-geschiedenis-spark.json.
spark/geschiedenis.json heeft geen bouwscript dat het hele bestand opnieuw maakt;
inhoud/beeldvragen/bron/zet_beelden.py hangt de beelden er rechtstreeks aan.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
MAP = "geschiedenis-spark"
PRENTEN = []

FOTOS = {
    "foto-menhir": "Eén grote, rechtopstaande steen in een veld, met mensen ernaast",
    "foto-vuursteenmijn": "Een mijngang in wit krijt met donkere knollen vuursteen in de wand",
    "foto-mummie": "Een Egyptische mummie in een beschilderde sarcofaag",
    "foto-berg-wolken": "Een hoge berg in Griekenland met wolken rond de top",
    "foto-drie-zuilen": "De bovenkanten van drie Griekse zuilen: eenvoudig, met krullen, met bladeren",
    "foto-romeinse-weg": "Een oude Romeinse weg van grote platte stenen met resten van zuilen",
    "foto-romeinse-muur": "Resten van een Romeinse stadsmuur in een park",
    "foto-potscherven": "Potscherven in de grond van een opgraving, met een borsteltje en een meetlatje",
    "foto-farao-strijdwagen": "Een tempelmuur met een reusachtige farao op een strijdwagen die kleine vijanden verplettert",
    "foto-mozaiek-vloer": "Een Romeinse vloermozaïek met een figuur met lier tussen dieren, met sierranden",
}

KOPPELING = [
    ("De prehistorie — deel 1", 22, "foto-menhir"),
    ("De prehistorie — deel 2", 21, "foto-vuursteenmijn"),
    ("Mesopotamië en Egypte — deel 1", 14, "foto-mummie"),
    ("Het oude Griekenland — deel 1", 12, "foto-berg-wolken"),
    ("Het oude Griekenland — deel 2", 15, "foto-drie-zuilen"),
    ("Het Romeinse Rijk — deel 1", 19, "foto-romeinse-weg"),
    ("Het Romeinse Rijk — deel 1", 22, "foto-romeinse-muur"),
    ("Bronnen, kunst en beeldvorming — deel 1", 8, "foto-potscherven"),
    ("Bronnen, kunst en beeldvorming — deel 1", 22, "foto-mozaiek-vloer"),
    ("Bronnen, kunst en beeldvorming — deel 2", 9, "foto-farao-strijdwagen"),
]
