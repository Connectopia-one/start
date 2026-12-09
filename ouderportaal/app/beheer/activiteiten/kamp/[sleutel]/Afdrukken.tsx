"use client";

/* Het voorblad op papier of als pdf; de knoppen gaan niet mee. */
export function Afdrukken() {
  return (
    <button
      type="button"
      onClick={() => window.print()}
      className="rounded-md bg-forest px-3 py-2 text-sm font-medium text-white hover:bg-forest-dark"
    >
      Voorblad afdrukken
    </button>
  );
}
