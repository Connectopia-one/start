"use client";

import { Formule } from "@/components/Formule";
import type { BijlagenSet, BijlageBlok } from "@/inhoud/bijlagen";

/**
 * De bijlagen van de Examencommissie boven de vragen (zie inhoud/bijlagen.ts).
 *
 * Elke bijlage klapt apart open, zodat het kadertje klein blijft tot een kind
 * het nodig heeft. Kim, 30 november 2026: een vraag als "Welk middel uit
 * bijlage 2?" moet je kunnen beantwoorden met die bijlage erbij, zoals je op
 * het examen met je hulpmiddelen werkt.
 */
export function Bijlagen({ set }: { set: BijlagenSet }) {
  return (
    <section className="rounded-xl border border-border bg-paper px-5 py-4">
      <h2 className="font-display text-base font-semibold text-ink">
        <span aria-hidden>📎</span> {set.titel}
      </h2>
      <p className="mt-1 text-sm text-ink-dim">{set.onder}</p>
      <div className="mt-3 space-y-2">
        {set.bijlagen.map((b) => (
          <details key={b.titel} className="rounded-lg border border-border bg-surface px-3 py-2">
            <summary className="cursor-pointer text-sm font-medium text-forest-dark">
              {b.titel}
            </summary>
            <div className="mt-2 space-y-2 text-sm leading-relaxed text-ink">
              {b.blokken.map((blok, i) => (
                <Blok key={i} blok={blok} />
              ))}
            </div>
          </details>
        ))}
      </div>
      <p className="mt-3 text-xs text-ink-dim">{set.bron}</p>
    </section>
  );
}

function Blok({ blok }: { blok: BijlageBlok }) {
  if (blok.soort === "p") {
    return (
      <p>
        <Formule tekst={blok.tekst} />
      </p>
    );
  }
  if (blok.soort === "lijst") {
    return (
      <ul className="list-disc space-y-1 pl-5">
        {blok.items.map((item, i) => (
          <li key={i}>
            <Formule tekst={item} />
          </li>
        ))}
      </ul>
    );
  }
  const metKop = blok.kop?.some((k) => k.trim() !== "");
  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse text-left text-[13px]">
        {metKop && (
          <thead>
            <tr>
              {blok.kop!.map((k, i) => (
                <th key={i} className="border border-border bg-paper px-2 py-1 font-semibold">
                  {k}
                </th>
              ))}
            </tr>
          </thead>
        )}
        <tbody>
          {blok.rijen.map((rij, i) => (
            <tr key={i}>
              {rij.map((cel, j) => (
                <td
                  key={j}
                  className={`border border-border px-2 py-1 align-top ${j === 0 ? "font-semibold" : ""}`}
                >
                  <Formule tekst={cel} />
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
