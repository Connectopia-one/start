/*
  "Alles in één blik": infographics bij een vak (Kim, 30 november 2026).

  De mama van een testgezin vroeg om sobere, duidelijke samenvattingen voor
  de visuele breintjes. Daar komen twee soorten bladen uit:

  - "Wat moet je kunnen?": één blad per vak, in kindertaal. De knop staat
    bovenaan de vakpagina, ook zonder volledige toegang.
  - Een samenvatting per hoofdstuk, met een tekening waar het kan. Die staat
    bij de leerstof van het hoofdstuk, naast de leerbundel.

  De bladen zelf staan in public/in-een-blik/<niveau>/<vak>/<naam>.webp (om
  te bekijken) en .pdf (om af te drukken), altijd met een witte achtergrond.
  De bron (html) en het script staan in /mnt/project-files/infographic-biologie-boost/ (project van Kim).

  Per vak: de namen van de hoofdstukken die een blad hebben. De naam is de
  titel zonder " — deel 1", " — deel 2" of " — pittig", omgezet naar kleine letters met
  streepjes (zie bladNaam). Deel 1, deel 2 en pittig delen dus één blad.
*/

type VakBladen = { vakblad: boolean; hoofdstukken: string[] };

export const inEenBlik: Record<string, VakBladen> = {
  "boost-doorstroom/biologie": {
    vakblad: true,
    hoofdstukken: [
      "homeostase-en-waterhuishouding-bij-planten",
      "van-prikkel-tot-reactie-en-het-zenuwstelsel",
      "het-oog",
      "het-oor-en-het-evenwicht",
      "de-spieren-en-de-klieren",
      "voortplanting-en-de-menstruatiecyclus",
      "biodiversiteit-en-micro-organismen",
      "gedrag-en-interactie",
      "materie-en-energiestromen-in-een-ecosysteem",
      "kringlopen-voedselrelaties-en-de-mens",
      "levensreddend-handelen",
      "wetenschappelijk-onderzoek-en-stem",
    ],
  },
};

export function bladNaam(titel: string): string {
  return titel
    .replace(/\s*[—–-]\s*(deel\s*\d+|pittig)\s*$/i, "")
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

type Blad = { bekijken: string; afdrukken: string };

function blad(niveau: string, vak: string, naam: string): Blad {
  const basis = `/in-een-blik/${niveau}/${vak}/${naam}`;
  return { bekijken: `${basis}.webp`, afdrukken: `${basis}.pdf` };
}

/** Het blad "Wat moet je kunnen?" van een vak, of null. */
export function vakblad(niveau: string, vak: string): Blad | null {
  const v = inEenBlik[`${niveau}/${vak}`];
  return v?.vakblad ? blad(niveau, vak, "wat-moet-je-kunnen") : null;
}

/** De samenvatting van een hoofdstuk, of null. */
export function hoofdstukblad(
  niveau: string,
  vak: string,
  titel: string,
): Blad | null {
  const v = inEenBlik[`${niveau}/${vak}`];
  const naam = bladNaam(titel);
  return v?.hoofdstukken.includes(naam) ? blad(niveau, vak, naam) : null;
}
