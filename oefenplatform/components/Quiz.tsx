"use client";

import Link from "next/link";
import { EnterToets } from "@/components/EnterToets";
import { useEffect, useMemo, useRef, useState } from "react";
import { MeldingKnop } from "@/components/MeldingKnop";
import { Leestekst, type Woord } from "@/components/Leestekst";
import { Prent } from "@/components/Prent";
import { Rekenmachine } from "@/components/Rekenmachine";
import type { Prent as PrentGegevens } from "@/lib/prent";
import { Formule } from "@/components/Formule";
import { EXAMENS_VOOR_STER } from "@/lib/examen";
import {
  haalExamenstand,
  haalOefenstand,
  registreerExamen,
  registreerSticker,
} from "@/app/voortgang-actions";
import { bewaarAntwoord } from "@/lib/bewaarAntwoord";
import { Voorleesknop } from "@/components/Voorleesknop";
import {
  KleurVraag,
  SleepVraag,
  VraagTekst,
  leesVraag,
} from "@/components/Figuren";
import {
  gegevenKeuzes,
  heeftMeerdereAntwoorden,
  invulAntwoorden,
  juisteKeuzes,
  schrijfInvul,
  schrijfKeuzes,
  woordkern,
  zelfdeKeuzes,
} from "@/lib/antwoord";
import { bewaarActiefKind, leesActiefKind } from "@/lib/actiefkind";
import { beurtnummer, type GetoondeVariant } from "@/lib/spellingvariant";
import { stellingZin, zonderOordeel } from "@/lib/uitleg";
import {
  alleJuist,
  instructie,
  keuzelijstJuist,
  keuzezinAlsTekst,
  leesKeuzezin,
  leesTabel,
  lijstVolgorde,
  type VraagType,
} from "@/lib/vraagvorm";
import { geschud, isJuistNieuw, sleepzinAlsTekst, zelfNakijken } from "@/lib/examenvormen";
import {
  Casus,
  HotspotVraag,
  KoppelVraag,
  OpenVraag,
  SleepZin,
  SorteerVraag,
  TekenVraag,
  VolgordeVraag,
  ZelfNakijken,
} from "@/components/Examenvormen";

/*
  toonVoortgang: staat er een voortgangsbalk bij de vragen van dit kind?

  Een ouder van twee kinderen meldde op 29 september 2026 dat haar ene kind
  blij was dat die balk er níét is (het zag hoeveel vragen er waren en
  blokkeerde), terwijl het andere er net door geholpen wordt: voorspelbaarheid.
  De keuze hangt dus aan het kind, niet aan het platform. De ouder zet ze op
  /account; standaard staat ze uit.
*/
type Kind = {
  id: string;
  naam: string;
  toonVoortgang?: boolean;
  /** Zachte kleur bij juist en fout na het nakijken. Standaard uit. */
  toonKleuren?: boolean;
  /** Een knop om de vraag en de uitleg te laten voorlezen. Standaard uit. */
  toonVoorlezen?: boolean;
  /** Sterretjes verdienen en figuurtjes kiezen (supabase/figuurtjes.sql). Standaard uit. */
  toonFiguurtjes?: boolean;
};

type Vraag = {
  id: string;
  /* tabel en keuzelijst: de vormen van het examen van de Examencommissie,
     zie lib/vraagvorm.ts. */
  type: VraagType;
  vraag: string;
  /** Een casus: de situatie die boven deze vraag staat, en boven de andere
   *  vragen van dezelfde casus. Zie lib/examenvormen.ts. */
  casus?: string | null;
  /** Leerstof die bedrijfs- en welzijnswetenschappen niet nodig hebben. */
  nietVoorDg?: boolean;
  opties: string[] | null;
  /** Een lijstje nummers betekent: er is meer dan één juist antwoord. */
  antwoord: number | string | boolean | number[] | string[] | Record<string, unknown>;
  uitleg: string | null;
  volgnummer: number;
  afbeeldingUrl?: string | null;
  /**
   * Per getoonde plaats het nummer dat de optie in de databank heeft. De opties
   * worden geschud voor ze getoond worden (zie lib/optievolgorde.ts), maar het
   * antwoord van een kind wordt opgeslagen met het nummer uit de databank, zodat
   * de pagina waar ouders meekijken blijft kloppen.
   */
  optieVolgorde?: number[] | null;
  /**
   * Wisselende woorden, enkel bij spelling. Beurt 1 is de vraag hierboven, de
   * lijst is beurt 2 en verder. Welke beurt dit kind krijgt, hangt af van hoe
   * vaak het deze vraag al maakte. Zie lib/spellingvariant.ts.
   */
  varianten?: GetoondeVariant[] | null;
  /** Uit welk hoofdstuk deze vraag komt. Enkel nodig op het examen, waar de
   *  vragen van alle hoofdstukken door elkaar lopen. */
  hoofdstukId?: string | null;
};

/**
 * Wat er bij een vraag hoort maar niet in de vraag staat: de tekst van
 * begrijpend lezen, of de prent die je moet beschrijven. Bij een hoofdstuk
 * staat dat boven de hele reeks; op het examen hangt het per vraag, want daar
 * komt de ene vraag uit een ander hoofdstuk dan de volgende.
 */
export type VraagContext = {
  leestekst?: string | null;
  woorden?: Woord[];
  prent?: PrentGegevens | null;
};

/** "derde" in plaats van "3de", voor de zin onder een feilloos examen. */
const RANG = [
  "",
  "eerste",
  "tweede",
  "derde",
  "vierde",
  "vijfde",
  "zesde",
  "zevende",
  "achtste",
  "negende",
  "tiende",
];
function rangwoord(n: number) {
  return RANG[n] ?? `${n}de`;
}

/** De vraag zoals dit kind ze nu voor zich krijgt, met het nummer van de beurt. */
function metBeurt(
  vraag: Vraag,
  beurten: number,
): { vraag: Vraag; beurt: number } {
  const lijst = vraag.varianten ?? [];
  const beurt = beurtnummer(beurten, lijst.length);
  if (beurt === 0) return { vraag, beurt };
  const v = lijst[beurt - 1];
  return { vraag: { ...vraag, ...v }, beurt };
}

/** Het aangeklikte antwoord omgerekend naar hoe het opgeslagen moet worden. */
function zoalsOpgeslagen(vraag: Vraag, gegeven: Gegeven): Gegeven {
  if (vraag.type !== "meerkeuze") return gegeven;
  const volgorde = vraag.optieVolgorde;
  if (!volgorde) return gegeven;
  const terug = (i: number) =>
    i >= 0 && i < volgorde.length ? volgorde[i] : i;
  if (Array.isArray(gegeven)) return gegeven.map(terug).sort((a, b) => a - b);
  if (typeof gegeven === "number") return terug(gegeven);
  return gegeven;
}

type Gegeven = string | number | boolean | number[] | null;

type Status = {
  gecontroleerd: boolean;
  correct: boolean;
  gegevenAntwoord: Gegeven;
  /* Sloeg het kind deze vraag over zonder iets in te vullen? Dan telt ze als
     fout, maar de zin erboven mag niet "Niet helemaal juist" zeggen: er was
     geen antwoord om juist of fout te zijn. Zie slaOver in Quiz. */
  overgeslagen?: boolean;
  /* Bij een open vraag of een tekening: het voorbeeldantwoord staat open en
     het kind moet nog zeggen of het juist was. */
  voorbeeld?: boolean;
};

/**
 * Zet een ingetypt antwoord om naar een vorm die we kunnen vergelijken.
 * Hoofdletters, een lidwoord vooraan ("de longen"), een punt achteraan en
 * dubbele spaties mogen het verschil niet maken tussen juist en fout — een
 * kind dat het antwoord kent, hoort het ook juist te hebben.
 */
function normaliseerAntwoord(waarde: string): string {
  const tekst = zonderAccenten(waarde)
    .trim()
    .toLowerCase()
    .replace(/[.!?]+$/, "")
    .replace(/\s+/g, " ")
    .replace(/^(de|het|een) /, "");
  return normaliseerGetal(tekst) ?? tekst;
}

/**
 * Haalt de accenten van een woord af: "tête" wordt "tete", "sœur" wordt
 * "soeur". Bij Frans staan er accenten in bijna elk antwoord, en die zijn op
 * een toetsenbord lastig te typen — de œ van sœur al helemaal. Een kind dat
 * het woord kent maar de ê niet vindt, hoort daarom niet fout te staan. De
 * juiste schrijfwijze blijft wel zichtbaar: staat er een accentverschil, dan
 * zet het platform het correcte woord erbij (zie AccentNota).
 */
function zonderAccenten(waarde: string): string {
  return waarde
    .replace(/œ/g, "oe")
    .replace(/Œ/g, "OE")
    .replace(/æ/g, "ae")
    .replace(/Æ/g, "AE")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "");
}

/**
 * Was het antwoord juist, maar schreef het kind het zonder de accenten? Dan
 * geven we het woord zoals het hoort te staan. De vakfiche Frans vraagt
 * uitdrukkelijk een redelijk correcte spelling, dus verzwijgen doen we het
 * verschil niet.
 */
function accentverschil(vraag: Vraag, gegeven: Gegeven): string | null {
  if (vraag.type !== "invultekst" || typeof gegeven !== "string") return null;
  const getypt = gegeven.trim().toLowerCase();
  const antwoorden = invulAntwoorden(vraag.antwoord);
  if (antwoorden.some((a) => getypt === a.toLowerCase())) return null;
  return (
    antwoorden.find(
      (a) =>
        a !== zonderAccenten(a) &&
        zonderAccenten(getypt) === zonderAccenten(a.toLowerCase()),
    ) ?? null
  );
}

/**
 * Was het antwoord juist, maar schreef het kind het met een kleine letter waar
 * een hoofdletter hoort? Dan zeggen we dat erbij.
 *
 * Marjolein meldde dit op 29 september 2026: bij "de Engelse naam voor de maand
 * december" stond in de uitleg dat een maand in het Engels een hoofdletter
 * krijgt, maar wie "december" typte, kreeg gewoon een vinkje. Fout rekenen is
 * te hard — een kind dat het woord kent, kent het — maar zwijgen klopt ook
 * niet, want dan spreekt het platform zichzelf tegen.
 *
 * Het gaat altijd over een echte hoofdletter in het antwoord: December,
 * Wednesday, Brussel, Mars, de O van zuurstof. Een gewoon woord staat in onze
 * bestanden nergens met een hoofdletter, dus niemand krijgt deze zin te zien
 * waar ze niet hoort.
 */
function hoofdletterverschil(vraag: Vraag, gegeven: Gegeven): string | null {
  if (vraag.type !== "invultekst" || typeof gegeven !== "string") return null;
  const getypt = gegeven.trim();
  const antwoorden = invulAntwoorden(vraag.antwoord);
  if (antwoorden.some((a) => getypt === a.trim())) return null;
  return (
    antwoorden.find(
      (a) =>
        a !== a.toLowerCase() &&
        getypt.toLowerCase() === a.trim().toLowerCase(),
    ) ?? null
  );
}

/**
 * Telt dit ingetypte antwoord als juist? Buiten de taalvakken tellen enkelvoud
 * en meervoud allebei mee: "kieuw" naast "kieuwen", "herbivoor" naast
 * "herbivoren". Zie woordkern in lib/antwoord.ts.
 */
function zelfdeWoord(
  getypt: string,
  antwoord: string,
  soepel: boolean,
): boolean {
  const a = normaliseerAntwoord(getypt);
  const b = normaliseerAntwoord(antwoord);
  if (a === b) return true;
  // "50%" en "50" zijn hetzelfde antwoord, ook bij een taalvak: dit gaat over
  // schrijfwijze van een getal, niet over spelling.
  if (zelfdeGetal(a, b)) return true;
  if (!soepel) return false;
  // Getallen laten we met rust: daar is 3 niet hetzelfde als 3en.
  if (/\d/.test(a) || /\d/.test(b)) return false;
  // Een spatie te veel of te weinig midden in een woord: "verbruiks goed" voor
  // "verbruiksgoed" (melding november 2026). Het kind kent het begrip, dus
  // buiten de taalvakken telt het juist. De juiste schrijfwijze komt eronder.
  if (zonderSpaties(a) === zonderSpaties(b)) return true;
  if (woordkern(a) === woordkern(b)) return true;
  return vollediger(a, b);
}

function zonderSpaties(tekst: string): string {
  return tekst.replace(/ /g, "");
}

/*
  Een vollediger antwoord dat het verwachte antwoord bevat, telt ook als juist.

  Amélie, enquête november 2026: "Christoffel Colombus" werd fout gerekend
  omdat er "Colombus" verwacht werd, en "Suliman I" omdat er "Suliman" stond.
  Een kind dat méér weet, hoort niet fout te staan.

  Voorzichtig: het verwachte antwoord moet er als geheel woord (of woorden)
  in staan, er mogen hooguit twee woorden bij komen, en die mogen geen
  ontkenning of opsomming zijn. Zo telt "niet Colombus" of "Colombus en
  Magellaan" niet als juist. Enkel buiten de taalvakken, net als enkelvoud en
  meervoud: bij een taalvak hoort de exacte vorm bij de leerstof.
*/
const GEEN_AANVULLING = new Set(["niet", "geen", "en", "of", "noch", "maar"]);

function vollediger(getypt: string, verwacht: string): boolean {
  const g = getypt.split(" ").filter(Boolean);
  const v = verwacht.split(" ").filter(Boolean);
  if (!v.length || g.length <= v.length || g.length > v.length + 2) return false;
  for (let start = 0; start + v.length <= g.length; start++) {
    if (v.every((w, i) => g[start + i] === w)) {
      const extra = [...g.slice(0, start), ...g.slice(start + v.length)];
      return !extra.some((w) => GEEN_AANVULLING.has(w));
    }
  }
  return false;
}

/**
 * Was het antwoord juist, maar schreef het kind het anders dan het hoort? Dan
 * zetten we de juiste schrijfwijze eronder: de accenten (tête) of de vorm die
 * we verwachtten (kieuwen). Verzwijgen doen we het verschil niet, want de
 * spelling hoort ook bij de leerstof.
 */
function schrijfwijzeNota(
  vraag: Vraag,
  gegeven: Gegeven,
  soepel: boolean,
): {
  tekst: string;
  soort: "accent" | "hoofdletter" | "spatie" | "vorm";
} | null {
  const accent = accentverschil(vraag, gegeven);
  if (accent) return { tekst: accent, soort: "accent" };
  const hoofdletter = hoofdletterverschil(vraag, gegeven);
  if (hoofdletter) return { tekst: hoofdletter, soort: "hoofdletter" };
  if (vraag.type !== "invultekst" || typeof gegeven !== "string" || !soepel)
    return null;
  const getypt = normaliseerAntwoord(gegeven);
  const antwoorden = invulAntwoorden(vraag.antwoord);
  if (antwoorden.some((a) => normaliseerAntwoord(a) === getypt)) return null;
  // Wie "50%" typte waar wij "50" schreven, hoeft geen verbetering te zien.
  if (antwoorden.some((a) => zelfdeGetal(getypt, normaliseerAntwoord(a))))
    return null;
  const spatie = antwoorden.find(
    (a) => zonderSpaties(normaliseerAntwoord(a)) === zonderSpaties(getypt),
  );
  if (spatie) return { tekst: spatie, soort: "spatie" };
  const anders = antwoorden.find((a) => zelfdeWoord(gegeven, a, true));
  return anders ? { tekst: anders, soort: "vorm" } : null;
}

/**
 * Een getal kan je op meer dan één juiste manier typen: "3,5" en "3.5",
 * "2 500" en "2500", "0,50" en "0,5". Is het antwoord een getal, dan
 * herleiden we het tot één vorm. Zo telt een kind dat het juiste getal typt
 * niet fout omdat het een punt gebruikte of een nul te veel schreef.
 */
function normaliseerGetal(tekst: string): string | null {
  const zonderSpaties = tekst.replace(/(\d) (?=\d{3}\b)/g, "$1");
  const treffer = zonderSpaties.match(/^(-?)(\d*)(?:[.,](\d+))?$/);
  if (!treffer || (!treffer[2] && !treffer[3])) return null;
  const heel = (treffer[2] || "0").replace(/^0+(?=\d)/, "");
  const deel = (treffer[3] ?? "").replace(/0+$/, "");
  const getal = deel ? `${heel},${deel}` : heel;
  return getal === "0" ? "0" : treffer[1] + getal;
}

/**
 * Een teken dat bij een getal hoort maar het antwoord niet verandert: het
 * procentteken, het euroteken en het gradenteken. Een kind dat "50%" typt op
 * "Hoeveel procent is de helft?" heeft het even goed als een kind dat "50"
 * typt — het wist het antwoord. Echte maateenheden (kg, m, cm, l) staan hier
 * bewust niet tussen: daar maakt de eenheid wél het verschil tussen juist en
 * fout.
 *
 * Gemeld door een kind uit de testgroep op 28 september 2026: "ik had 50%
 * ingetypt maar het was fout. Het goede antwoord was 50."
 */
const GETALTEKENS: { teken: RegExp; soort: string }[] = [
  {
    teken: /^\s*(%|procent|percent)\s*|\s*(%|procent|percent)\s*$/,
    soort: "procent",
  },
  { teken: /^\s*(€|euro)\s*|\s*(€|euro)\s*$/, soort: "euro" },
  // "40°C", "40 °C" en "40 graden Celsius" zijn hetzelfde als 40 (melding
  // 15 december 2026: "40°C" stond fout bij een vraag "in °C").
  {
    teken:
      /^\s*(°\s*c|°|graden celsius|graden|graad)\s*|\s*(°\s*c|°|graden celsius|graden|graad)\s*$/,
    soort: "graden",
  },
];

/**
 * Splitst "50%" in het getal 50 en het soort teken. Staat er geen getal in,
 * dan geeft dit niets terug en verandert er niets aan de vergelijking.
 */
function getalMetTeken(tekst: string): { getal: string; soort: string } | null {
  for (const { teken, soort } of GETALTEKENS) {
    if (!teken.test(tekst)) continue;
    const kaal = normaliseerGetal(tekst.replace(teken, "").trim());
    if (kaal) return { getal: kaal, soort };
  }
  const kaal = normaliseerGetal(tekst.trim());
  return kaal ? { getal: kaal, soort: "" } : null;
}

/**
 * Is dit hetzelfde getal, op een teken na dat er niet toe doet? "50" en "50%"
 * wel, "50%" en "50 euro" niet — wie een ander teken meetypt, bedoelt iets
 * anders.
 */
function zelfdeGetal(getypt: string, antwoord: string): boolean {
  const a = getalMetTeken(getypt);
  const b = getalMetTeken(antwoord);
  if (!a || !b || a.getal !== b.getal) return false;
  return a.soort === b.soort || a.soort === "" || b.soort === "";
}

function isCorrect(vraag: Vraag, gegeven: Gegeven, soepel = false): boolean {
  if (gegeven === null) return false;
  if (vraag.type === "invultekst") {
    // Staat er meer dan één antwoord in, dan telt elk ervan juist. Zie lib/antwoord.ts.
    return invulAntwoorden(vraag.antwoord).some((a) =>
      zelfdeWoord(String(gegeven), a, soepel),
    );
  }
  // Bij meerkeuze moet het aangeduide precies overeenkomen met wat juist is.
  // Wie er één aanduidt terwijl er twee juist waren, heeft de vraag fout — net
  // zoals op het examen, waar daar geen halve punten voor bestaan.
  if (vraag.type === "meerkeuze") {
    return zelfdeKeuzes(gegevenKeuzes(gegeven), juisteKeuzes(vraag.antwoord));
  }
  // Een tabel en een keuzelijst: alles of niets, net als op het examen.
  if (vraag.type === "tabel") {
    const tabel = leesTabel(vraag.opties, vraag.antwoord);
    return Boolean(tabel) && alleJuist(gegeven, tabel!.juist);
  }
  if (vraag.type === "keuzelijst") {
    return alleJuist(gegeven, keuzelijstJuist(vraag.antwoord));
  }
  // Volgorde, koppelen, sorteren, slepen en klikken: zie lib/examenvormen.ts.
  const nieuw = isJuistNieuw(vraag, gegeven);
  if (nieuw !== null) return nieuw;
  return gegeven === vraag.antwoord;
}

/** Heeft het kind al iets aangeduid of ingevuld? */
function isIngevuld(gegeven: Gegeven): boolean {
  if (gegeven === null || gegeven === "") return false;
  // Bij een tabel of een keuzelijst staat -1 waar nog niets gekozen is.
  return !Array.isArray(gegeven) || gegeven.some((n) => n >= 0);
}

function VraagKaart({
  vraag,
  status,
  alsVakjes,
  soepel,
  onAntwoord,
  onControleer,
  onOordeel,
  kleuren = false,
  voorlezen = false,
}: {
  vraag: Vraag;
  status: Status;
  /** Knoppen om de vraag en de uitleg te laten voorlezen (instelling per kind). */
  voorlezen?: boolean;
  /** Na het nakijken het juiste antwoord zacht groen kleuren (instelling per kind). */
  kleuren?: boolean;
  /** Vakjes in plaats van bolletjes: er kan meer dan één antwoord juist zijn. */
  alsVakjes: boolean;
  /** Buiten de taalvakken telt een enkelvoud ook als het meervoud gevraagd is. */
  soepel: boolean;
  onAntwoord: (v: string | number | boolean | number[]) => void;
  onControleer: (vanToetsenbord?: boolean) => void;
  /** Bij een open vraag of een tekening: wat het kind zelf zegt na het voorbeeld. */
  onOordeel: (juist: boolean) => void;
}) {
  const gegeven = status.gegevenAntwoord;
  // Een invulvraag kan ook een kleur- of sleepoefening zijn, zie Figuren.tsx.
  const { interactie } = leesVraag(vraag.vraag);
  /* De vaste zin van het examen boven de vraag, zie lib/vraagvorm.ts. */
  const opdracht = instructie(vraag.type, {
    vakjes: alsVakjes,
    interactie: Boolean(interactie),
    vraag,
  });
  const zelf = zelfNakijken(vraag.type);
  const tabel = vraag.type === "tabel" ? leesTabel(vraag.opties, vraag.antwoord) : null;
  /* Bij een tabel en een keuzelijst is het antwoord een lijstje met per rij of
     per keuzelijst een nummer; -1 is: nog niets gekozen. */
  const perPlaats = Array.isArray(gegeven) ? (gegeven as number[]) : [];
  const kiesOp = (plaats: number, aantal: number, keuze: number) => {
    const nu = Array.from({ length: aantal }, (_, i) => perPlaats[i] ?? -1);
    nu[plaats] = keuze;
    onAntwoord(nu);
  };

  return (
    <div className="rounded-xl border border-border bg-surface p-5">
      {opdracht && (
        <p className="mb-2 text-xs text-ink-dim">
          {opdracht.zin}
          {opdracht.punten && <span className="block">{opdracht.punten}</span>}
        </p>
      )}

      {vraag.nietVoorDg && (
        <p className="mb-2 inline-block rounded-full bg-sky-100 px-3 py-0.5 text-xs font-medium text-sky-900">
          Niet nodig voor bedrijfs- en welzijnswetenschappen
        </p>
      )}

      {vraag.casus && <Casus tekst={vraag.casus} />}

      {voorlezen && (
        <div className="mb-2">
          <Voorleesknop
            tekst={[
              vraag.casus ?? "",
              leesVraag(vraag.vraag).kaal,
              ...(vraag.type === "meerkeuze" && vraag.opties
                ? vraag.opties.map((o, i) => `${String.fromCharCode(65 + i)}: ${o}.`)
                : []),
            ]
              .filter(Boolean)
              .join(" ")}
          />
        </div>
      )}

      {vraag.type === "keuzelijst" ? (
        <KeuzeZin
          vraag={vraag}
          gekozen={perPlaats}
          uitgeschakeld={status.gecontroleerd}
          onKies={kiesOp}
        />
      ) : vraag.type === "sleepzin" ? (
        <SleepZin
          vraag={vraag}
          gekozen={perPlaats}
          nagekeken={status.gecontroleerd}
          onKies={onAntwoord}
        />
      ) : (
        <VraagTekst tekst={vraag.vraag} />
      )}

      {/* Bij klikken op de prent en bij tekenen is de afbeelding zelf de
          plaats waar je antwoordt; die staat dan hieronder, niet hier. */}
      {vraag.afbeeldingUrl && vraag.type !== "hotspot" && vraag.type !== "tekenen" && (
        // eslint-disable-next-line @next/next/no-img-element
        <img
          src={vraag.afbeeldingUrl}
          alt="Afbeelding bij deze vraag"
          className="mt-3 max-h-64 rounded-md border border-border"
        />
      )}

      {vraag.type === "meerkeuze" && (
        <div className="mt-3 space-y-2">
          {vraag.opties?.map((optie, i) => {
            const aangeduid = alsVakjes
              ? gegevenKeuzes(gegeven).includes(i)
              : gegeven === i;
            /* Kleuren bij de antwoorden, enkel als de ouder het aanzette
               (Febe en Margot, enquête november 2026). Zacht: het juiste
               antwoord lichtgroen, een fout gekozen antwoord lichtoranje. */
            const nagekekenKleur =
              kleuren && status.gecontroleerd
                ? juisteKeuzes(vraag.antwoord).includes(i)
                  ? "border-forest bg-forest/15"
                  : aangeduid
                    ? "border-amber bg-amber/10"
                    : null
                : null;
            return (
              <label
                key={i}
                className={`flex cursor-pointer items-center gap-2 rounded-md border px-3 py-2 text-sm ${
                  nagekekenKleur ??
                  (aangeduid ? "border-forest bg-forest/5" : "border-border")
                }`}
              >
                <input
                  type={alsVakjes ? "checkbox" : "radio"}
                  name={vraag.id}
                  checked={aangeduid}
                  disabled={status.gecontroleerd}
                  onChange={() => {
                    if (!alsVakjes) return onAntwoord(i);
                    const nu = gegevenKeuzes(gegeven);
                    onAntwoord(
                      nu.includes(i)
                        ? nu.filter((k) => k !== i)
                        : [...nu, i].sort((a, b) => a - b),
                    );
                  }}
                  className="accent-forest"
                />
                <Formule tekst={optie} />
              </label>
            );
          })}
        </div>
      )}

      {vraag.type === "waarofniet" && (
        <div className="mt-3 flex gap-2">
          {[true, false].map((optie) => (
            <button
              key={String(optie)}
              type="button"
              data-keuze
              disabled={status.gecontroleerd}
              onClick={() => onAntwoord(optie)}
              className={`rounded-md border px-4 py-2 text-sm ${
                kleuren && status.gecontroleerd && vraag.antwoord === optie
                  ? "border-forest bg-forest/15 text-forest-dark"
                  : kleuren && status.gecontroleerd && gegeven === optie
                    ? "border-amber bg-amber/10 text-ink"
                    : gegeven === optie
                      ? "border-forest bg-forest/5 text-forest-dark"
                      : "border-border text-ink"
              }`}
            >
              {optie ? "Waar" : "Niet waar"}
            </button>
          ))}
        </div>
      )}

      {vraag.type === "tabel" && tabel && (
        <JuistFoutTabel
          vraag={vraag}
          tabel={tabel}
          gekozen={perPlaats}
          nagekeken={status.gecontroleerd}
          onKies={(rij, kolom) => kiesOp(rij, tabel.rijen.length, kolom)}
        />
      )}

      {vraag.type === "volgorde" && (
        <VolgordeVraag
          vraag={vraag}
          gekozen={Array.isArray(gegeven) ? (gegeven as number[]) : null}
          nagekeken={status.gecontroleerd}
          onKies={onAntwoord}
        />
      )}

      {vraag.type === "koppelen" && (
        <KoppelVraag
          vraag={vraag}
          gekozen={perPlaats}
          nagekeken={status.gecontroleerd}
          onKies={(rij, keuze) => kiesOp(rij, vraag.opties?.length ?? 0, keuze)}
        />
      )}

      {vraag.type === "sorteren" && (
        <SorteerVraag
          vraag={vraag}
          gekozen={perPlaats}
          nagekeken={status.gecontroleerd}
          onKies={(kaartje, kolom) => kiesOp(kaartje, vraag.opties?.length ?? 0, kolom)}
        />
      )}

      {vraag.type === "hotspot" && (
        <HotspotVraag
          vraag={vraag}
          afbeeldingUrl={vraag.afbeeldingUrl}
          gekozen={Array.isArray(gegeven) ? (gegeven as number[]) : null}
          nagekeken={status.gecontroleerd}
          onKies={onAntwoord}
        />
      )}

      {vraag.type === "open" && (
        <OpenVraag
          vraag={vraag}
          gekozen={typeof gegeven === "string" ? gegeven : null}
          nagekeken={status.gecontroleerd || Boolean(status.voorbeeld)}
          onKies={onAntwoord}
        />
      )}

      {vraag.type === "tekenen" && (
        <TekenVraag
          afbeeldingUrl={vraag.afbeeldingUrl}
          nagekeken={status.gecontroleerd || Boolean(status.voorbeeld)}
          onKies={onAntwoord}
        />
      )}

      {vraag.type === "invultekst" && interactie?.soort === "kleur" && (
        <KleurVraag
          vorm={interactie.vorm}
          delen={interactie.delen}
          uitgeschakeld={status.gecontroleerd}
          onAntwoord={onAntwoord}
        />
      )}

      {vraag.type === "invultekst" &&
        interactie?.soort === "sleep" &&
        vraag.opties && (
          <SleepVraag
            id={vraag.id}
            items={vraag.opties}
            richting={interactie.richting}
            uitgeschakeld={status.gecontroleerd}
            onAntwoord={onAntwoord}
          />
        )}

      {vraag.type === "invultekst" && !interactie && (
        /*
          Geen hulp van de browser of de telefoon in dit vakje.

          Een ouder meldde op 1 oktober 2026 dat een verkeerd gespeld antwoord
          meteen een rode kronkellijn kreeg: het kind wist dus al dat het fout
          was voor het op Controleer klikte, en dat nodigt uit tot gokken in
          plaats van tot nadenken. Erger nog op een telefoon, waar de
          autocorrectie een spelfout stilletjes zou rechtzetten en het kind
          niets meer leert.

          spellCheck zet de kronkellijn uit, autoCorrect de stille verbetering,
          autoCapitalize de hoofdletter die een telefoon er vanzelf van maakt,
          en autoComplete het lijstje met wat hier eerder getypt werd.
        */
        <input
          type="text"
          disabled={status.gecontroleerd}
          value={typeof gegeven === "string" ? gegeven : ""}
          onChange={(e) => onAntwoord(e.target.value)}
          /* Febe vroeg op 5 oktober 2026 of ze haar antwoord ook met enter kon
             indienen. Dat doet enter nu, en daarna springt de aandacht naar
             Volgende, zodat een tweede enter haar naar de volgende vraag
             brengt zonder dat ze naar de muis moet grijpen. */
          onKeyDown={(e) => {
            if (e.key !== "Enter" || status.gecontroleerd) return;
            if (!isIngevuld(gegeven)) return;
            e.preventDefault();
            onControleer(true);
          }}
          spellCheck={false}
          autoCorrect="off"
          autoCapitalize="off"
          autoComplete="off"
          className="mt-3 w-full rounded-md border border-border bg-paper px-3 py-2 text-sm text-ink outline-none focus:border-forest focus:ring-1 focus:ring-forest"
          placeholder="Typ je antwoord..."
        />
      )}

      {!status.gecontroleerd && zelf && status.voorbeeld ? (
        <ZelfNakijken voorbeeld={String(vraag.antwoord ?? "")} onOordeel={onOordeel} />
      ) : !status.gecontroleerd ? (
        <button
          type="button"
          onClick={() => onControleer()}
          disabled={!isIngevuld(gegeven)}
          className="mt-4 rounded-md bg-forest px-4 py-2 text-sm font-medium text-white transition hover:bg-forest-dark disabled:cursor-not-allowed disabled:opacity-40"
        >
          {zelf ? "Toon het voorbeeldantwoord" : "Controleer"}
        </button>
      ) : (
        <div
          className={`mt-4 rounded-md px-3 py-2 text-sm ${
            /* Zacht oranje en geen rood bij een fout. Sarah, enquête
               november 2026, over faalangst; Kim: "in de klas noemen we een
               fout een leeropportuniteit en gaan we samen op zoek naar wat
               het wel is." Het telt nog altijd als fout, zoals op het
               examen; enkel de toon is milder. */
            status.correct
              ? "bg-forest/10 text-forest-dark"
              : "bg-amber/10 text-ink"
          }`}
        >
          <p className="font-medium">
            {status.correct
              ? "Juist!"
              : status.overgeslagen
                ? "Je sloeg deze vraag over, dus ze telt als fout. Kijk mee wat het is:"
                : "Nog niet helemaal. Kijk mee wat het wel is:"}
          </p>
          {status.correct &&
            (() => {
              const nota = schrijfwijzeNota(
                vraag,
                status.gegevenAntwoord,
                soepel,
              );
              if (!nota) return null;
              return (
                <p className="mt-1 text-ink">
                  {nota.soort === "accent"
                    ? "Let op de accenten: je schrijft het als "
                    : nota.soort === "hoofdletter"
                      ? "Let op de hoofdletter: je schrijft het als "
                      : nota.soort === "spatie"
                        ? "Let op de spatie: je schrijft het als "
                        : "Wij schreven het als "}
                  <strong>{nota.tekst}</strong>.
                </p>
              );
            })()}
          {!status.correct && vraag.type === "invultekst" && (
            <p className="mt-1 text-ink">
              Juist was:{" "}
              <strong>
                <Formule tekst={schrijfInvul(vraag.antwoord)} />
              </strong>
            </p>
          )}
          {/* Kim, 6 november 2026: wie het eigenlijk juist had maar anders
              schreef, mag dat melden. Kim rekent het dan alsnog juist, met de
              ster erbij als het hoofdstuk daarna helemaal juist is. */}
          {!status.correct &&
            !status.overgeslagen &&
            vraag.type === "invultekst" && (
              <p className="mt-1 text-xs text-ink-dim">
                Had je het eigenlijk juist, maar anders geschreven? Meld het
                met de knop bij deze vraag. Dan kijken we het na en rekenen we
                het alsnog juist.
              </p>
            )}
          {/* Ook bij een vraag met rondjes (één juist antwoord) staat er nu
              welk antwoord juist was. Vroeger enkel bij vakjes, en dan zag
              een kind zonder kleuren nergens wat het wel moest zijn (melding
              10 november 2026). */}
          {!status.correct &&
            vraag.type === "meerkeuze" &&
            vraag.opties && (
            <p className="mt-1 text-ink">
              {juisteKeuzes(vraag.antwoord).length > 1
                ? `Er waren ${juisteKeuzes(vraag.antwoord).length} juiste antwoorden: `
                : "Juist was: "}
              <strong>
                {/* Een optie kan een formule zijn, zoals \(1\) liter. Zonder
                    <Formule> stonden de schuine strepen van die markering hier
                    gewoon in de verbetering. Sandy meldde dat op 21 oktober
                    2026 bij "Hoeveel liter is een kubieke decimeter?". */}
                <Formule
                  tekst={schrijfKeuzes(
                    vraag.opties,
                    juisteKeuzes(vraag.antwoord),
                  )}
                />
              </strong>
            </p>
          )}
          {/* Bij waar of niet waar stond nergens wat er nu eigenlijk van de
              stelling klopt. "Juist!" ging over het antwoord van het kind, en
              de uitleg begon met "Niet juist." over de stelling. Febe meldde
              dat dat verwarring geeft, dus staat het er nu met zoveel woorden,
              en haalt zonderOordeel het dubbele woordje weg. */}
          {!status.correct && vraag.type === "keuzelijst" && (
            <p className="mt-1 text-ink">
              Juist was:{" "}
              <strong>
                <Formule
                  tekst={keuzezinAlsTekst(
                    vraag.vraag,
                    keuzelijstJuist(vraag.antwoord),
                  )}
                />
              </strong>
            </p>
          )}
          {zelf && !status.overgeslagen && (
            <p className="mt-1 text-ink">
              {status.correct ? "Je keek jezelf na en vond het juist." : "Je keek jezelf na: nog niet helemaal."}
            </p>
          )}
          {zelf && (
            <p className="mt-1 whitespace-pre-line text-ink">
              Voorbeeldantwoord: <Formule tekst={String(vraag.antwoord ?? "")} />
            </p>
          )}
          {!status.correct && vraag.type === "sleepzin" && (
            <p className="mt-1 text-ink">
              Juist was:{" "}
              <strong>
                <Formule tekst={sleepzinAlsTekst(vraag.vraag, vraag.opties, vraag.antwoord as number[])} />
              </strong>
            </p>
          )}
          {!status.correct && tabel && (
            <p className="mt-1 text-ink">
              In de tabel zie je bij elke rij met een vinkje wat juist was.
            </p>
          )}
          {vraag.type === "waarofniet" &&
            typeof vraag.antwoord === "boolean" && (
              <p className="mt-1 text-ink">{stellingZin(vraag.antwoord)}</p>
            )}
          {vraag.uitleg && (
            <p className="mt-1 text-ink">
              <Formule tekst={zonderOordeel(vraag.uitleg)} />
            </p>
          )}
          {voorlezen && vraag.uitleg && (
            <div className="mt-2">
              <Voorleesknop tekst={zonderOordeel(vraag.uitleg)} label="Lees de uitleg voor" />
            </div>
          )}
        </div>
      )}
    </div>
  );
}

/*
  Een tabel met per rij een uitspraak en per kolom een keuze, meestal juist of
  fout. Zo vraagt het examen van de Examencommissie waar of niet waar: nooit
  één losse uitspraak, altijd een rijtje. Zie lib/vraagvorm.ts.

  Na het nakijken krijgt de juiste kolom van elke rij een vinkje, en een rij
  die het kind fout had een rode rand, zodat je ziet wáár het misliep.
*/
/*
  Meldingen van ouders, 26 en 27 november 2026: bij juist of fout zat er een
  patroon in de rijen (vaak juist bovenaan, of juist en fout om beurten). Net
  als bij de opties van een meerkeuzevraag (lib/optievolgorde.ts) zetten we de
  rijen daarom bij het tonen door elkaar, vast per vraag, zodat een herladen
  pagina dezelfde volgorde toont. Het antwoord blijft per rij bewaard zoals in
  de databank, dus niets hoeft opnieuw ingeladen te worden. Verwijst de vraag
  of de uitleg naar "de eerste zin" of "de laatste uitspraak", dan blijft de
  volgorde staan. Een volgorde waarin juist en fout netjes om beurten komen,
  krijgt nog een kleine wissel.
*/
const VERWIJST_NAAR_PLAATS =
  /\b(eerste|tweede|derde|vierde|vijfde|zesde|laatste|bovenste|onderste)\s+(zin|zinnen|rij|rijen|uitspraak|uitspraken|bewering|stelling)\b/i;

function rijVolgorde(vraag: Vraag, juist: number[]): number[] {
  const aantal = juist.length;
  const tekst = `${vraag.vraag ?? ""} ${vraag.uitleg ?? ""}`;
  if (aantal < 2 || VERWIJST_NAAR_PLAATS.test(tekst)) {
    return Array.from({ length: aantal }, (_, i) => i);
  }
  const volgorde = geschud(vraag.id, 7, aantal);
  const omBeurten =
    aantal >= 3 &&
    volgorde.every((r, i) => i === 0 || juist[r] !== juist[volgorde[i - 1]]);
  if (omBeurten) {
    // J F J F wordt J F F J: de laatste twee wisselen van plaats.
    [volgorde[aantal - 2], volgorde[aantal - 1]] = [volgorde[aantal - 1], volgorde[aantal - 2]];
  }
  return volgorde;
}

function JuistFoutTabel({
  vraag,
  tabel,
  gekozen,
  nagekeken,
  onKies,
}: {
  vraag: Vraag;
  tabel: { rijen: string[]; kolommen: string[]; juist: number[] };
  gekozen: number[];
  nagekeken: boolean;
  onKies: (rij: number, kolom: number) => void;
}) {
  const volgorde = rijVolgorde(vraag, tabel.juist);
  return (
    <div className="mt-3 overflow-x-auto">
      <table className="w-full border-collapse text-sm">
        <thead>
          <tr>
            <th className="border-b border-border px-2 py-1.5 text-left font-normal text-ink-dim">
              <span className="sr-only">Uitspraak</span>
            </th>
            {tabel.kolommen.map((k) => (
              <th
                key={k}
                className="w-16 border-b border-border px-2 py-1.5 text-center font-medium text-ink"
              >
                {k}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {volgorde.map((r) => {
            const rij = tabel.rijen[r];
            const fout = nagekeken && gekozen[r] !== tabel.juist[r];
            return (
              <tr
                key={r}
                className={fout ? "bg-danger/5" : undefined}
              >
                <td className="border-b border-border px-2 py-2 text-ink">
                  <Formule tekst={rij} />
                </td>
                {tabel.kolommen.map((k, c) => (
                  <td
                    key={k}
                    className="border-b border-border px-2 py-2 text-center"
                  >
                    <label className="inline-flex cursor-pointer items-center gap-1">
                      <input
                        type="radio"
                        name={`${vraag.id}-rij-${r}`}
                        checked={gekozen[r] === c}
                        disabled={nagekeken}
                        onChange={() => onKies(r, c)}
                        className="accent-forest"
                        aria-label={`${k} bij rij ${r + 1}`}
                      />
                      {nagekeken && tabel.juist[r] === c && (
                        <span className="text-forest-dark" aria-label="juist">
                          ✓
                        </span>
                      )}
                    </label>
                  </td>
                ))}
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

/*
  Een zin met een keuzelijst waar een woord ontbreekt, zoals op het examen:
  "De raaklijn is een [lijst] rechte." Er kunnen er meerdere in één zin staan.
  De opties worden per lijst geschud, want wie de zin schrijft, zet het juiste
  woord bijna altijd vooraan. Bewaard wordt het nummer uit de databank.
*/
function KeuzeZin({
  vraag,
  gekozen,
  uitgeschakeld,
  onKies,
}: {
  vraag: Vraag;
  gekozen: number[];
  uitgeschakeld: boolean;
  onKies: (plaats: number, aantal: number, keuze: number) => void;
}) {
  const stukken = leesKeuzezin(vraag.vraag);
  const aantal = stukken.filter((s) => s.soort === "lijst").length;
  return (
    <p className="font-medium leading-loose text-ink">
      {stukken.map((s, i) =>
        s.soort === "tekst" ? (
          <Formule key={i} tekst={s.tekst} />
        ) : (
          <select
            key={i}
            value={gekozen[s.nummer] ?? -1}
            disabled={uitgeschakeld}
            onChange={(e) => onKies(s.nummer, aantal, Number(e.target.value))}
            aria-label={`Keuzelijst ${s.nummer + 1}`}
            className="mx-1 rounded-md border border-border bg-paper px-2 py-1 text-sm font-normal text-ink outline-none focus:border-forest focus:ring-1 focus:ring-forest"
          >
            <option value={-1}>kies...</option>
            {lijstVolgorde(vraag.id, s.nummer, s.opties.length).map((k) => (
              <option key={k} value={k}>
                {s.opties[k]}
              </option>
            ))}
          </select>
        ),
      )}
    </p>
  );
}

export function Quiz({
  vragen: alleVragen,
  kinderen = [],
  hoofdstukId,
  taalvak = false,
  examen = false,
  examenVakId,
  examenNiveau,
  examenSleutel,
  rekenmachine = false,
  contexten,
  altijdVoorlezen = false,
}: {
  /**
   * De voorleesknop staat altijd aan, ook zonder instelling per kind. Voor
   * 🎒 Ready (3de en 4de leerjaar): een kind van 8 leest nog niet altijd vlot.
   */
  altijdVoorlezen?: boolean;
  vragen: Vraag[];
  kinderen?: Kind[];
  hoofdstukId?: string;
  /**
   * Per hoofdstuk de leestekst of de prent die bij zijn vragen hoort. Alleen
   * het examen geeft dit mee: daar loopt alles door elkaar, en een vraag als
   * "in die tekst over de schoolreis vertrekt de bus om zes uur" is zonder die
   * tekst niet te beantwoorden. Door Kim gemeld op 13 oktober 2026.
   */
  contexten?: Record<string, VraagContext>;
  /** Bij een taalvak wordt een ingetypt antwoord streng vergeleken. */
  taalvak?: boolean;
  /**
   * Een examen over een heel vak (zie app/niveaus/[niveau]/[vak]/examen).
   * Dan wordt er niets bijgehouden: geen antwoorden, geen sticker, geen vinkje
   * bij een hoofdstuk. Een examen is een meting van wat je al kan, geen les,
   * en het zou de voortgang van hoofdstukken die je nog niet maakte vervuilen.
   * Gevraagd door een tester van de Examencommissie op 12 oktober 2026.
   */
  examen?: boolean;
  /**
   * Bij een examen: om welk vak en welk niveau het gaat. Daarmee telt een
   * feilloos examen mee voor de examenster van dat vak. Het afgelegde examen
   * komt in een eigen tabel terecht (zie supabase/examens.sql) en laat de
   * vinkjes en de sterren van de hoofdstukken onaangeroerd, want dat was de
   * hele reden waarom een examen niets bijhield.
   */
  examenVakId?: string;
  examenNiveau?: string;
  /**
   * Bij een examen: de naam waaronder een lopend examen bewaard wordt, zodat
   * een kind na verversen verder kan waar het was. Zie de examenpagina.
   */
  examenSleutel?: string;
  /**
   * Een rekenmachine onder de vraag. Alleen bij het examen van een rekenvak
   * (zie lib/rekenvak.ts), want bij Frans staat ze enkel in de weg.
   */
  rekenmachine?: boolean;
}) {
  const [statussen, setStatussen] = useState<Record<string, Status>>(() =>
    Object.fromEntries(
      alleVragen.map((v) => [
        v.id,
        { gecontroleerd: false, correct: false, gegevenAntwoord: null },
      ]),
    ),
  );
  const [actiefKindId, setActiefKindId] = useState<string | null>(null);

  /*
    Gevraagd door een testgezin op 30 september 2026: "Telkens als je
    teruggaat naar een hoofdstuk die je al eerder hebt gedaan, start je
    volledig opnieuw. Zou het mogelijk zijn om enkel de vragen te krijgen die
    nog niet eerder werden opgelost?"

    Het is bewust een keuze en geen automatische filter. Een kind dat iets
    weken geleden juist had, mag dat gerust nog eens oefenen, en veel
    kinderen doen een hoofdstuk net graag een tweede keer helemaal. Daarom
    start het hoofdstuk altijd met álle vragen; wie wil, klikt de andere knop.

    null betekent: nog niet opgehaald, of er valt niets op te halen.
  */
  const [alJuist, setAlJuist] = useState<Set<string> | null>(null);
  /* Hoe vaak dit kind elke vraag al maakte, voor de wisselende woorden bij
     spelling. null betekent: nog niet opgehaald. */
  const [beurten, setBeurten] = useState<Record<string, number> | null>(null);
  /*
    Welke vragen het kind nu voor zich krijgt.

      "alles"     — het hele hoofdstuk opnieuw
      "verder"    — enkel de vragen die het nog nooit maakte
      "nietJuist" — enkel de vragen die het nog niet juist had

    Kim, 30 september 2026: "nu kan je enkel kiezen tussen of het heel
    hoofdstuk of die je fout had. niet waar je gebleven was." Wie halverwege
    stopte, wil gewoon verder. Dat is iets anders dan de fouten overdoen: bij
    "verder" vallen ook de vragen weg die het kind fóút had, want die maakte
    het al.
  */
  const [lijstKeuze, setLijstKeuze] = useState<
    "alles" | "verder" | "nietJuist"
  >("alles");
  // Telt mee bij "Opnieuw proberen", zodat ook wat een kind ingekleurd of
  // gesleept had weer leeg begint.
  const [ronde, setRonde] = useState(0);
  /*
    Eén vraag tegelijk op het scherm, niet de hele lijst onder elkaar. Kim op
    29 september 2026: "om bij het oefen gedeelte mss de oefeningen 1 per 1 te
    tonen ipv een scroll lijst. zo kunnen ze ook echt vraag per vraag een fout
    melden moest er 1 zijn."
  */
  const [huidige, setHuidige] = useState(0);
  const vraagKop = useRef<HTMLDivElement>(null);
  const volgendeKnop = useRef<HTMLButtonElement>(null);
  const eersteKeer = useRef(true);

  // Na "Volgende" begint de nieuwe vraag bovenaan, anders sta je midden in de
  // vorige te kijken. Bij het openen van het hoofdstuk niet scrollen.
  useEffect(() => {
    if (eersteKeer.current) {
      eersteKeer.current = false;
      return;
    }
    vraagKop.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  }, [huidige]);

  useEffect(() => {
    if (!kinderen.length) return;
    const opgeslagen = leesActiefKind();
    const geldig = opgeslagen && kinderen.some((k) => k.id === opgeslagen);
    // Synchroniseert met localStorage (een externe bron) na mount — bewust hier,
    // niet in de lazy state-initializer, om een server/client-mismatch te vermijden.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setActiefKindId(geldig ? opgeslagen : kinderen[0].id);
  }, [kinderen]);

  const kiesKind = (id: string) => {
    setActiefKindId(id);
    bewaarActiefKind(id);
    // Een ander kind heeft een andere voorgeschiedenis, dus de lijst gaat terug
    // naar alle vragen tot we weten wat dít kind al juist had.
    setAlJuist(null);
    setBeurten(null);
    setLijstKeuze("alles");
  };

  /* Wat had dit kind in dit hoofdstuk al juist? Mislukt de vraag, dan blijft
     alJuist leeg en krijgt het kind gewoon alle vragen: nooit minder oefenen
     door een fout. */
  useEffect(() => {
    if (!actiefKindId || !hoofdstukId) return;
    let geannuleerd = false;
    haalOefenstand(actiefKindId, hoofdstukId)
      .then((stand) => {
        if (geannuleerd) return;
        setAlJuist(new Set(stand.juist));
        setBeurten(stand.beurten);
      })
      .catch(() => {
        // Lukt het ophalen niet, dan krijgt het kind alle vragen en de vraag
        // zoals ze in de databank staat. Nooit minder oefenen door een fout.
        if (!geannuleerd) setBeurten({});
      });
    return () => {
      geannuleerd = true;
    };
  }, [actiefKindId, hoofdstukId]);

  /* De vragen die het kind nu voor zich krijgt, elk in de beurt die bij dit
     kind hoort. Bij een vraag zonder wisselende woorden is dat altijd de vraag
     zelf, en dat zijn ze bijna allemaal. */
  const vragen = useMemo(() => {
    let lijst = alleVragen;
    if (lijstKeuze === "nietJuist" && alJuist)
      lijst = alleVragen.filter((v) => !alJuist.has(v.id));
    if (lijstKeuze === "verder" && beurten)
      lijst = alleVragen.filter((v) => !(beurten[v.id] ?? 0));
    return lijst.map((v) => metBeurt(v, beurten?.[v.id] ?? 0));
  }, [lijstKeuze, alJuist, alleVragen, beurten]);

  /* Heeft dit hoofdstuk wisselende woorden, dan wachten we met tonen tot we
     weten welke beurt dit kind krijgt. Anders staat er even het ene woord en
     een tel later het andere. Een hoofdstuk zonder varianten wacht nergens op
     en verandert dus niet.

     Alleen wachten als er ook echt iets opgehaald wordt. Een examen loopt over
     alle hoofdstukken heen en heeft dus geen hoofdstukId: dan haalt de effect
     hierboven niets op, blijft `beurten` leeg en bleef het examen hangen op
     "Even kijken welke woorden er deze keer aan de beurt zijn...". Zonder
     hoofdstuk krijgt elke vraag gewoon haar eerste beurt. */
  const heeftVarianten = alleVragen.some((v) => (v.varianten ?? []).length > 0);
  const wachtOpBeurt =
    heeftVarianten && Boolean(actiefKindId) && Boolean(hoofdstukId) && !beurten;

  // Hoeveel vragen van dit hoofdstuk staan er nog open? Is dat er geen enkele,
  // of zijn het er evenveel als het hoofdstuk telt, dan valt er niets te
  // kiezen en tonen we de balk niet.
  const nogOpen = alJuist
    ? alleVragen.filter((v) => !alJuist.has(v.id)).length
    : alleVragen.length;
  // En hoeveel heeft het nog nooit gemaakt? Dat is waar het gebleven was.
  const nooitGemaakt = beurten
    ? alleVragen.filter((v) => !(beurten[v.id] ?? 0)).length
    : 0;
  const toonKeuze = Boolean(
    alJuist && nogOpen > 0 && nogOpen < alleVragen.length,
  );

  // Staat er in dit hoofdstuk één vraag met meer dan één juist antwoord, dan
  // krijgen álle meerkeuzevragen vakjes. Zou enkel die ene vraag vakjes hebben,
  // dan verklapt het vakje het antwoord en oefent het kind net niet waar het om
  // gaat: zelf zien hoeveel antwoorden er juist zijn.
  // Bewust over het hele hoofdstuk en niet over de lijst van dit moment: of
  // er vakjes staan mag niet veranderen naargelang een kind alles opnieuw
  // doet of enkel de overige vragen.
  const alsVakjes = alleVragen.some((v) => heeftMeerdereAntwoorden(v));

  /* Tellen doen we over de vragen die het kind nú voor zich heeft, niet over
     alle statussen: staat de lijst op "enkel wat ik nog niet juist had", dan
     zou de balk anders vragen meetellen die niet op het scherm komen. */
  const aantalGecontroleerd = vragen.filter(
    (v) => statussen[v.vraag.id]?.gecontroleerd,
  ).length;
  const aantalCorrect = vragen.filter(
    (v) => statussen[v.vraag.id]?.correct,
  ).length;
  const klaar = vragen.length > 0 && aantalGecontroleerd === vragen.length;
  const perfect = klaar && aantalCorrect === vragen.length;

  /* De sticker hangt aan "alle vragen van dit hoofdstuk juist". Staat de lijst
     op enkel de overige vragen, dan waren de andere al juist — dat is net
     waarom ze wegvielen — dus is het hoofdstuk op dat moment volledig juist en
     is de sticker verdiend. */
  /* Bij "verder waar je gebleven was" vallen ook de fout beantwoorde vragen
     weg. Die zijn dan nóg niet juist, dus is het hoofdstuk niet volledig juist
     en is de ster niet verdiend. Vandaar deze controle: samen met wat al juist
     stond, moet de lijst op het scherm het hele hoofdstuk dekken. */
  const getoond = new Set(vragen.map((v) => v.vraag.id));
  const lijstDektAlles = alleVragen.every(
    (v) => getoond.has(v.id) || alJuist?.has(v.id),
  );

  const stickerGegeven = useRef(false);
  useEffect(() => {
    if (!perfect || !lijstDektAlles || !actiefKindId || !hoofdstukId) return;
    if (stickerGegeven.current) return;
    stickerGegeven.current = true;
    let geannuleerd = false;
    /* Lukt het bewaren niet, dan proberen we het nog twee keer, en daarna mag
       een volgende ronde in dit hoofdstuk het opnieuw proberen. Een ster die
       een kind verdiend heeft, mag niet wegvallen omdat de verbinding net even
       wegviel. */
    const bewaar = async () => {
      for (const wacht of [0, 2000, 8000]) {
        if (wacht) await new Promise((klaar) => setTimeout(klaar, wacht));
        if (geannuleerd) return;
        const gelukt = await registreerSticker(actiefKindId, hoofdstukId).catch(
          () => false,
        );
        if (gelukt) return;
      }
      if (!geannuleerd) stickerGegeven.current = false;
    };
    void bewaar();
    return () => {
      geannuleerd = true;
    };
  }, [perfect, lijstDektAlles, actiefKindId, hoofdstukId]);

  /*
    De examenster: drie keer een examen zonder fouten. Kim op 14 oktober 2026:
    "misschien moeten ze als ze minstens 3 x feilloos, dus zonder fouten, een
    examen afleggen toch een examensticker krijgen?"

    null betekent: nog niet opgehaald, of er valt niets op te halen.
  */
  const [feilloosExamens, setFeilloosExamens] = useState<number | null>(null);
  useEffect(() => {
    if (!examen || !examenVakId || !examenNiveau || !actiefKindId) return;
    let geannuleerd = false;
    haalExamenstand(actiefKindId, examenVakId, examenNiveau)
      .then((n) => {
        if (!geannuleerd) setFeilloosExamens(n);
      })
      .catch(() => {});
    return () => {
      geannuleerd = true;
    };
  }, [examen, examenVakId, examenNiveau, actiefKindId]);

  /* Eén keer per geopend examen bewaren. "Opnieuw proberen" neemt dezelfde
     veertig vragen, dus dat telt niet als een tweede examen: anders had een
     kind de ster na drie keer dezelfde vragen. Wie een nieuw examen wil, klikt
     op Nieuw examen en krijgt andere vragen. */
  const examenBewaard = useRef(false);

  /*
    Verder waar je was na verversen. Kim, 24 november 2026: "als het vast
    hangt door het internet en je moet verversen dat ze hun examen vanaf
    vraag 1 opnieuw moeten doen. dat zorgde wel voor frustratie."
    De vragen gaan in een koekje (de examenpagina kiest er dan dezelfde), de
    antwoorden en de vraag waar het kind stond in de browser zelf. Een dag
    later, of na een afgewerkt examen, begint het weer vers.
  */
  const opslagNaam = examenSleutel ? `examen-${examenSleutel}` : null;
  const vraagIds = alleVragen.map((v) => v.id).join(".");
  const hersteld = useRef(false);
  useEffect(() => {
    if (!opslagNaam || hersteld.current) return;
    hersteld.current = true;
    // Een vers examen via "Nieuw examen": de vlag uit de adresbalk halen,
    // anders geeft verversen opnieuw een ander examen.
    const adres = new URL(window.location.href);
    if (adres.searchParams.has("nieuw")) {
      adres.searchParams.delete("nieuw");
      window.history.replaceState(null, "", adres.toString());
    }
    document.cookie = `${opslagNaam}=${vraagIds}; path=/; max-age=86400; samesite=lax`;
    try {
      const ruw = window.localStorage.getItem(opslagNaam);
      if (!ruw) return;
      const bewaard = JSON.parse(ruw) as {
        ids: string;
        statussen: Record<string, Status>;
        huidige: number;
      };
      if (bewaard.ids !== vraagIds) return;
      // Eén keer na het laden: localStorage bestaat pas in de browser.
      // eslint-disable-next-line react-hooks/set-state-in-effect
      setStatussen((s) => ({ ...s, ...bewaard.statussen }));
      setHuidige(Math.min(bewaard.huidige, alleVragen.length - 1));
    } catch {
      // Niets terug te zetten: gewoon vanaf het begin.
    }
  }, [opslagNaam, vraagIds, alleVragen.length]);
  useEffect(() => {
    if (!opslagNaam || !hersteld.current) return;
    try {
      if (klaar) {
        // Afgewerkt: de volgende keer een nieuw examen.
        window.localStorage.removeItem(opslagNaam);
        document.cookie = `${opslagNaam}=; path=/; max-age=0`;
        return;
      }
      document.cookie = `${opslagNaam}=${vraagIds}; path=/; max-age=86400; samesite=lax`;
      window.localStorage.setItem(
        opslagNaam,
        JSON.stringify({ ids: vraagIds, statussen, huidige }),
      );
    } catch {
      // Vol of geblokkeerd: dan gewoon niet bewaren.
    }
  }, [opslagNaam, vraagIds, statussen, huidige, klaar]);
  useEffect(() => {
    if (!examen || !examenVakId || !examenNiveau || !actiefKindId) return;
    if (!klaar || examenBewaard.current) return;
    examenBewaard.current = true;
    /* Per vraag: juist of fout en wat het kind antwoordde, zodat de ouder
       en de begeleiding achteraf zien wat er misliep. Kim, 24 november 2026:
       "we kunnen niet zien hoeveel ze halen op het examen en wat ze fout
       doen". */
    const perVraag = vragen.map(({ vraag: v }) => ({
      v: v.id,
      j: Boolean(statussen[v.id]?.correct),
      g: zoalsOpgeslagen(v, statussen[v.id]?.gegevenAntwoord ?? null),
    }));
    registreerExamen(
      actiefKindId,
      examenVakId,
      examenNiveau,
      vragen.length,
      aantalCorrect,
      perVraag,
    )
      .then(setFeilloosExamens)
      .catch(() => {});
  }, [
    examen,
    examenVakId,
    examenNiveau,
    actiefKindId,
    klaar,
    vragen,
    statussen,
    aantalCorrect,
  ]);

  const opnieuw = () => {
    stickerGegeven.current = false;
    setRonde((r) => r + 1);
    setHuidige(0);
    setStatussen(
      Object.fromEntries(
        alleVragen.map((v) => [
          v.id,
          { gecontroleerd: false, correct: false, gegevenAntwoord: null },
        ]),
      ),
    );
  };

  /* Van de ene lijst naar de andere. In elke richting begint het kind met een
     schone lei. */
  const kiesLijst = (keuze: "alles" | "verder" | "nietJuist") => {
    setLijstKeuze(keuze);
    opnieuw();
  };

  if (!vragen.length) {
    return (
      <p className="mt-8 text-sm text-ink-dim">
        Er zijn nog geen vragen in dit hoofdstuk.
      </p>
    );
  }

  const { vraag, beurt } = vragen[Math.min(huidige, vragen.length - 1)];
  /* Staat het kind op de laatste vraag van zijn reeks, dan is "Volgende" geen
     stap vooruit meer. Is er elders nog een vraag open, dan brengt de knop het
     daarnaartoe; is er niets meer open, dan staat ze grijs en zegt de regel
     eronder waarom. Zonder dat liep een kind vast op een reeks van één vraag. */
  const laatsteVanDeReeks = huidige >= vragen.length - 1;
  const dezeNagekeken = Boolean(statussen[vraag.id]?.gecontroleerd);
  /* Een vraag die het kind oversloeg. Eerst vooruit kijken, dan pas terug.
     Dit zocht vanaf het begin van de lijst, dus bracht de knop een kind dat
     vragen oversloeg telkens naar vraag 1, en daar liep het weer naar het
     einde: het hoofdstuk leek eindeloos te herbeginnen. Gemeld door Kim op
     4 oktober 2026, bij Mats in logaritmen deel 2. */
  const openVooruit = vragen.findIndex(
    (v, i) => i > huidige && !statussen[v.vraag.id]?.gecontroleerd,
  );
  const openTerug = vragen.findIndex(
    (v, i) => i < huidige && !statussen[v.vraag.id]?.gecontroleerd,
  );
  /* Pas als deze vraag zelf nagekeken is, brengt de knop het kind naar een
     overgeslagen vraag. Anders kon een kind dat niets controleerde met
     "Volgende" eindeloos rondjes blijven draaien. */
  const nogOpenElders =
    openVooruit >= 0 ? openVooruit : dezeNagekeken ? openTerug : -1;
  // Springt de knop naar een vraag die eerder in de reeks staat, dan zegt de
  // regel eronder dat erbij. Zonder die uitleg lijkt het platform te herbeginnen.
  const springtTerug =
    laatsteVanDeReeks && nogOpenElders >= 0 && nogOpenElders < huidige;
  const toonBalk = Boolean(
    kinderen.find((k) => k.id === actiefKindId)?.toonVoortgang,
  );
  const perVragen = vragen.length
    ? Math.round((aantalGecontroleerd / vragen.length) * 100)
    : 0;

  /* Wat er onder een feilloos examen komt te staan. Zolang de stand niet
     opgehaald of bewaard is, blijft het bij de score zelf. */
  const examenZin = (() => {
    const alles = `Alle ${vragen.length} vragen juist.`;
    if (feilloosExamens === null) return alles;
    if (feilloosExamens === EXAMENS_VOOR_STER)
      return `${alles} Dat is je ${rangwoord(feilloosExamens)} feilloze examen van dit vak: de examenster is binnen!`;
    if (feilloosExamens > EXAMENS_VOOR_STER)
      return `${alles} Dat is je ${rangwoord(feilloosExamens)} feilloze examen van dit vak, en de examenster staat al op je naam.`;
    const nog = EXAMENS_VOOR_STER - feilloosExamens;
    return `${alles} Nog ${nog} ${nog === 1 ? "keer" : "keer"} zonder fouten en je verdient de examenster van dit vak.`;
  })();

  /* Nakijken en verdergaan staan hier apart, want de knoppen én de entertoets
     doen allebei net hetzelfde. */
  const controleerHuidige = (vanToetsenbord?: boolean, oordeel?: boolean) => {
    /* Een open vraag of een tekening kijkt een computer niet na. Eerst komt
       het voorbeeldantwoord; pas als het kind zelf zegt of het juist was, is
       de vraag nagekeken. Zie lib/examenvormen.ts. */
    if (zelfNakijken(vraag.type) && oordeel === undefined) {
      setStatussen((s) => ({
        ...s,
        [vraag.id]: { ...s[vraag.id], voorbeeld: true },
      }));
      return;
    }
    const correct =
      oordeel ??
      isCorrect(vraag, statussen[vraag.id].gegevenAntwoord, !taalvak);
    setStatussen((s) => ({
      ...s,
      [vraag.id]: { ...s[vraag.id], gecontroleerd: true, correct },
    }));
    if (actiefKindId && !examen) {
      bewaarAntwoord(
        actiefKindId,
        vraag.id,
        hoofdstukId ?? null,
        correct,
        zoalsOpgeslagen(vraag, statussen[vraag.id].gegevenAntwoord),
        beurt,
      );
    }
    if (vanToetsenbord) {
      // preventScroll, want de uitleg verschijnt net boven de knop en
      // die mag niet onder het kind weg springen.
      requestAnimationFrame(() =>
        volgendeKnop.current?.focus({ preventScroll: true }),
      );
    }
  };

  const gaVerder = () =>
    laatsteVanDeReeks
      ? setHuidige(nogOpenElders)
      : setHuidige((i) => Math.min(vragen.length - 1, i + 1));

  /* Een vraag die een kind bewust overslaat, telt als fout.

     Nele Somers meldde op 8 oktober 2026 bij Geschiedenis, Tijd en tijdlijn:
     "ik kan gewoon zeggen ik wil deze vraag niet doen en op volgende
     klikken." Dat klopte. De vraag bleef open staan, telde nergens mee, en
     het kind zag de uitleg niet. Kim besliste dezelfde dag dat overslaan nul
     hoort te geven, want de vraag is niet gemaakt, en dat de uitleg er dan
     wél bij hoort.

     Daarom springt de knop niet meteen door. Ze keert de vraag om, zet ze op
     fout en toont het juiste antwoord met de uitleg. Pas de tweede klik
     brengt het kind naar de volgende vraag. Zo blijft overslaan mogelijk --
     een kind dat vastzit, mag verder -- maar het levert wel een uitleg op en
     geen gratis doorgang. */
  const slaOver = () => {
    setStatussen((s) => ({
      ...s,
      [vraag.id]: {
        ...s[vraag.id],
        gecontroleerd: true,
        correct: false,
        overgeslagen: true,
      },
    }));
    if (actiefKindId && !examen) {
      bewaarAntwoord(
        actiefKindId,
        vraag.id,
        hoofdstukId ?? null,
        false,
        zoalsOpgeslagen(vraag, statussen[vraag.id].gegevenAntwoord),
        beurt,
      );
    }
  };

  const huidigeIsIngevuld = isIngevuld(
    statussen[vraag.id]?.gegevenAntwoord ?? null,
  );

  /* Wie wél iets invulde en toch op deze knop klikt, bedoelt nakijken en geen
     overslaan. Zijn antwoord fout rekenen omdat hij de verkeerde knop nam,
     zou niet eerlijk zijn. */
  const volgendeKnopActie = () => {
    if (dezeNagekeken) return gaVerder();
    if (huidigeIsIngevuld) return controleerHuidige();
    slaOver();
  };

  /* Wat de entertoets doet op de vraag waar het kind nu staat. Staat de knop
     Volgende grijs, dan doet enter ook niets; anders zou het lijken alsof er
     iets gebeurde. */
  const enterActie = () => {
    if (klaar) return;
    if (dezeNagekeken) {
      if (laatsteVanDeReeks && nogOpenElders < 0) return;
      gaVerder();
      return;
    }
    // Bij het voorbeeldantwoord kiest het kind zelf een knop.
    if (statussen[vraag.id]?.voorbeeld) return;
    if (isIngevuld(statussen[vraag.id]?.gegevenAntwoord ?? null)) {
      controleerHuidige(true);
    }
  };

  /* Wat er bij déze vraag hoort: de leestekst of de prent van haar hoofdstuk.
     Bij een hoofdstuk staat dat al boven de hele reeks en is `contexten` leeg;
     op het examen hangt het aan de vraag waar je nu op staat. */
  const context = vraag?.hoofdstukId
    ? contexten?.[vraag.hoofdstukId]
    : undefined;

  return (
    <div className="mt-8 space-y-4">
      {kinderen.length > 1 && (
        <div className="flex items-center gap-2 text-sm">
          <label htmlFor="actief-kind" className="text-ink-dim">
            Wie oefent er:
          </label>
          <select
            id="actief-kind"
            value={actiefKindId ?? ""}
            onChange={(e) => kiesKind(e.target.value)}
            className="rounded-md border border-border bg-surface px-2 py-1 text-sm outline-none focus:border-forest focus:ring-1 focus:ring-forest"
          >
            {kinderen.map((k) => (
              <option key={k.id} value={k.id}>
                {k.naam}
              </option>
            ))}
          </select>
        </div>
      )}
      {kinderen.length === 0 && (
        <p className="rounded-md bg-info/10 px-3 py-2 text-xs text-info">
          Voortgang wordt niet bijgehouden.{" "}
          <Link href="/account" className="underline underline-offset-2">
            Voeg een kind toe aan je account
          </Link>{" "}
          om een rapport per kind te krijgen.
        </p>
      )}

      {toonKeuze && (
        <div className="rounded-xl border border-border bg-surface px-4 py-3">
          <p className="text-sm text-ink">
            Je was hier al eens bezig.{" "}
            {nooitGemaakt > 0
              ? nooitGemaakt === 1
                ? "Er is nog één vraag die je nog niet maakte."
                : `Er zijn nog ${nooitGemaakt} vragen die je nog niet maakte.`
              : "Je maakte alle vragen al een keer."}{" "}
            {nogOpen === 1
              ? "Eén vraag had je nog niet juist."
              : `${nogOpen} vragen had je nog niet juist.`}
          </p>
          <div className="mt-2 flex flex-wrap gap-2">
            {nooitGemaakt > 0 && (
              <button
                type="button"
                onClick={() => kiesLijst("verder")}
                aria-pressed={lijstKeuze === "verder"}
                className={`rounded-md px-3 py-1.5 text-sm transition ${
                  lijstKeuze === "verder"
                    ? "bg-forest text-paper"
                    : "border border-border text-ink hover:border-forest"
                }`}
              >
                Verder waar je gebleven was
              </button>
            )}
            <button
              type="button"
              onClick={() => kiesLijst("nietJuist")}
              aria-pressed={lijstKeuze === "nietJuist"}
              className={`rounded-md px-3 py-1.5 text-sm transition ${
                lijstKeuze === "nietJuist"
                  ? "bg-forest text-paper"
                  : "border border-border text-ink hover:border-forest"
              }`}
            >
              {nogOpen === 1
                ? "Enkel die ene vraag"
                : `Enkel die ${nogOpen} die je nog niet juist had`}
            </button>
            <button
              type="button"
              onClick={() => kiesLijst("alles")}
              aria-pressed={lijstKeuze === "alles"}
              className={`rounded-md px-3 py-1.5 text-sm transition ${
                lijstKeuze === "alles"
                  ? "bg-forest text-paper"
                  : "border border-border text-ink hover:border-forest"
              }`}
            >
              Alle {alleVragen.length} opnieuw
            </button>
          </div>
        </div>
      )}

      {toonBalk && (
        <div className="sticky top-2 z-10 rounded-xl border border-border bg-surface/95 px-4 py-3 backdrop-blur">
          <div className="flex flex-wrap items-baseline justify-between gap-x-3">
            <p className="text-sm font-medium text-ink">
              {aantalGecontroleerd} van de {vragen.length} nagekeken
            </p>
            <p className="text-xs text-ink-dim">
              {klaar
                ? "Je bent er helemaal door."
                : `Nog ${vragen.length - aantalGecontroleerd} te gaan.`}
            </p>
          </div>
          <div
            role="progressbar"
            aria-valuemin={0}
            aria-valuemax={vragen.length}
            aria-valuenow={aantalGecontroleerd}
            aria-label="Hoeveel vragen je al nagekeken hebt"
            className="mt-2 h-2 w-full overflow-hidden rounded-full bg-border"
          >
            <div
              className="h-full rounded-full bg-forest transition-all duration-300"
              style={{ width: `${perVragen}%` }}
            />
          </div>
        </div>
      )}

      {examen && feilloosExamens !== null && !klaar && (
        <p className="rounded-md border border-amber/40 bg-amber/10 px-3 py-2 text-xs text-ink">
          {feilloosExamens >= EXAMENS_VOOR_STER
            ? `🏅 Je hebt de examenster van dit vak, met ${feilloosExamens} ${
                feilloosExamens === 1 ? "feilloos examen" : "feilloze examens"
              }.`
            : feilloosExamens === 0
              ? `Leg dit examen ${EXAMENS_VOOR_STER} keer zonder fouten af en je verdient de examenster van dit vak.`
              : `Je legde dit examen al ${feilloosExamens} keer zonder fouten af. Nog ${
                  EXAMENS_VOOR_STER - feilloosExamens
                } keer en de examenster is binnen.`}
        </p>
      )}

      {alsVakjes && (
        <p className="rounded-md bg-amber/10 px-3 py-2 text-xs text-ink">
          Let op: bij de vragen met vierkante vakjes in dit{" "}
          {examen ? "examen" : "hoofdstuk"} kan er méér dan één antwoord juist
          zijn. Duid alles aan wat klopt. Net als op het examen krijg je de
          vraag maar goed als je ze allemaal hebt, niet de helft. In een
          keuzelijst (kies...) is er altijd maar één antwoord juist.
        </p>
      )}

      <EnterToets doe={enterActie} />

      <div ref={vraagKop} className="scroll-mt-4">
        {context?.prent && (
          <div className="mb-4">
            <Prent prent={context.prent} />
          </div>
        )}
        {context?.leestekst && (
          <div className="mb-4">
            <Leestekst
              /* Een eigen sleutel per hoofdstuk: ga je naar een vraag uit een
                 ander hoofdstuk, dan staat die tekst weer opengeklapt. */
              key={`leestekst-${vraag.hoofdstukId}`}
              tekst={context.leestekst}
              woorden={context.woorden ?? []}
            />
          </div>
        )}
        {wachtOpBeurt ? (
          <p className="rounded-xl border border-border bg-surface px-5 py-8 text-center text-sm text-ink-dim">
            Even kijken welke woorden er deze keer aan de beurt zijn...
          </p>
        ) : (
          <VraagKaart
            key={`${vraag.id}-${beurt}-${ronde}`}
            vraag={vraag}
            status={statussen[vraag.id]}
            alsVakjes={alsVakjes}
            soepel={!taalvak}
            onAntwoord={(v) =>
              setStatussen((s) => ({
                ...s,
                [vraag.id]: { ...s[vraag.id], gegevenAntwoord: v },
              }))
            }
            onControleer={controleerHuidige}
            onOordeel={(juist) => controleerHuidige(false, juist)}
            kleuren={Boolean(
              kinderen.find((k) => k.id === actiefKindId)?.toonKleuren,
            )}
            voorlezen={
              altijdVoorlezen ||
              Boolean(kinderen.find((k) => k.id === actiefKindId)?.toonVoorlezen)
            }
          />
        )}

        {rekenmachine && <Rekenmachine />}

        {/* Melden bij de vraag zelf: je staat erop, dus je hoeft ze niet meer
            uit een lijst te kiezen. */}
        {hoofdstukId && (
          <MeldingKnop
            key={`melding-${vraag.id}`}
            hoofdstukId={hoofdstukId}
            vragen={[]}
            /* Het nummer dat de vraag in het hélé hoofdstuk heeft, niet in
               de lijst die dit kind nu voor zich heeft. Anders meldt een
               kind "vraag 2" terwijl het in Beheer vraag 7 is. */
            vasteVraag={{
              id: vraag.id,
              volgnummer: alleVragen.findIndex((v) => v.id === vraag.id) + 1,
            }}
          />
        )}
      </div>

      <div className="flex items-center justify-between gap-3">
        <button
          type="button"
          onClick={() => setHuidige((i) => Math.max(0, i - 1))}
          disabled={huidige === 0}
          className="rounded-md border border-border px-4 py-2 text-sm text-ink-dim transition hover:border-forest hover:text-ink disabled:cursor-not-allowed disabled:opacity-40"
        >
          &larr; Vorige
        </button>

        {/* Het nummer staat er alleen als de ouder de voortgangsbalk aanzette.
            Voor een kind dat blokkeert op "nog zeventien te gaan" is dat net
            wat je niet wil tonen. */}
        {toonBalk && (
          <p className="text-xs text-ink-dim">
            Vraag {huidige + 1} van {vragen.length}
          </p>
        )}

        <button
          ref={volgendeKnop}
          type="button"
          onClick={() => volgendeKnopActie()}
          disabled={
            (dezeNagekeken && laatsteVanDeReeks && nogOpenElders < 0) ||
            // Het voorbeeldantwoord staat open: eerst zelf nakijken.
            Boolean(!dezeNagekeken && statussen[vraag.id]?.voorbeeld)
          }
          className={`rounded-md px-4 py-2 text-sm font-medium transition disabled:cursor-not-allowed disabled:opacity-40 ${
            statussen[vraag.id]?.gecontroleerd
              ? "bg-forest text-white hover:bg-forest-dark"
              : "border border-border text-ink-dim hover:border-forest hover:text-ink"
          }`}
        >
          {!dezeNagekeken ? (
            statussen[vraag.id]?.voorbeeld ? (
              "Kijk eerst jezelf na"
            ) : huidigeIsIngevuld ? (
              zelfNakijken(vraag.type) ? "Toon het voorbeeld" : "Controleer"
            ) : (
              "Overslaan"
            )
          ) : (
            <>
              {springtTerug
                ? `Naar vraag ${nogOpenElders + 1} `
                : laatsteVanDeReeks && nogOpenElders >= 0
                  ? "Nog te doen "
                  : "Volgende "}
              &rarr;
            </>
          )}
        </button>
      </div>

      {/* Waarom die knop grijs staat. Een testgezin liep hier vast: het kind
          stond op de laatste vraag van haar reeks, had ze nog niet nagekeken,
          en kon dus niet verder. Er stond niets bij, dus leek het platform
          kapot. Nu zegt het zelf wat er nog moet gebeuren. */}
      {dezeNagekeken && laatsteVanDeReeks && nogOpenElders < 0 && !klaar && (
        <p className="text-center text-xs text-ink-dim">
          Dit is de laatste vraag van deze reeks.
        </p>
      )}

      {/* Wat Overslaan doet, staat erbij. Een kind hoort te weten dat het een
          nul kost voor het klikt, en niet pas erna. */}
      {!dezeNagekeken && !huidigeIsIngevuld && (
        <p className="text-center text-xs text-ink-dim">
          Overslaan mag, maar de vraag telt dan als fout. Je krijgt wel de
          uitleg te zien.
        </p>
      )}

      {/* En waarom de knop naar een eerdere vraag gaat. Zonder deze regel leek
          het alsof het hoofdstuk vanaf nul herbegon. */}
      {springtTerug && (
        <p className="text-center text-xs text-ink-dim">
          Dit was de laatste vraag van de reeks. Vraag {nogOpenElders + 1} sloeg
          je over, dus die komt nu nog.
        </p>
      )}

      {klaar && (
        <div
          className={`rounded-xl border px-5 py-4 text-center ${
            perfect
              ? "border-amber/40 bg-amber/10"
              : "border-forest/30 bg-forest/10"
          }`}
        >
          {perfect ? (
            <>
              <p className="text-3xl">{examen ? "🏅" : "🌟"}</p>
              <p className="mt-1 font-display text-lg font-semibold text-amber">
                {examen ? "Examen zonder fouten!" : "Sticker verdiend!"}
              </p>
              <p className="mt-1 text-sm text-ink">
                {examen ? examenZin : null}
                {!examen &&
                  `Alle ${vragen.length} vragen juist — helemaal correct, knap gedaan!`}
              </p>
            </>
          ) : (
            <p className="font-display text-lg font-semibold text-forest-dark">
              Je scoorde {aantalCorrect} / {vragen.length}
            </p>
          )}
          {!examen && kinderen.find((k) => k.id === actiefKindId)?.toonFiguurtjes && (
            <p className="mt-2 text-sm text-ink">
              ⭐ Hoofdstuk afgewerkt, dat is een sterretje!{" "}
              <Link href="/badges#figuurtjes" className="font-semibold underline underline-offset-2">
                Kies een figuurtje
              </Link>
            </p>
          )}
          <button
            type="button"
            onClick={opnieuw}
            className={`mt-3 rounded-md border px-4 py-2 text-sm font-medium transition ${
              perfect
                ? "border-amber text-amber hover:bg-amber/10"
                : "border-forest text-forest-dark hover:bg-forest/10"
            }`}
          >
            Opnieuw proberen
          </button>
        </div>
      )}
    </div>
  );
}
