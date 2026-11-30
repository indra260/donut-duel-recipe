#!/usr/bin/env python3
"""Donut Duel entry: writes one complete donut recipe for 1 kg of
high-protein flour to /output/entry.txt.

Python 3, standard library only, no network, deterministic output.
"""

import os

RECIPE = (
    "Donut Duel: 1 kg High-Protein Flour Donuts (makes 24)\n"
    "\n"
    "Dough (baker's % of flour): 1000 g high-protein flour (100%), "
    "11 g instant yeast (1.1%), 120 g sugar (12%), 2 eggs, 100 g "
    "(10%), 420 ml warm milk (42%), 80 g butter (8%), "
    "15 g salt (1.5%).\n"
    "\n"
    "Mix flour, yeast and sugar. Add the eggs and warm milk (35°C) "
    "and knead 8 minutes. Add salt and butter, then knead 10 minutes "
    "more until smooth and windowpane-thin. Bulk proof 60-90 minutes "
    "until doubled. Roll 1.5 cm thick, cut rings, proof 30-45 "
    "minutes until puffy.\n"
    "\n"
    "Fry at 170-175°C, 60-90 sec per side, until golden. "
    "Drain on a wire rack.\n"
    "\n"
    "Glazes: (1) Classic vanilla - whisk 150 g icing sugar, "
    "3 tbsp milk and vanilla. (2) Chocolate - melt 100 g dark "
    "chocolate with 1 tbsp butter and dip while warm.\n"
    "\n"
    "Fail-proof tips: (1) Keep the oil at 170-175°C - too cool and "
    "the donuts soak up grease. (2) Never over-proof: dough that "
    "collapses in the fryer will not rise again. (3) Cool on a rack, "
    "not paper, so steam escapes and the donuts stay soft."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
