#!/usr/bin/env python3
"""One Perfect Dish: Nasi Goreng Kampung.

A small program whose only output is one concrete Indonesian recipe:
Nasi Goreng Kampung (village-style fried rice), for 2 servings.
Stdlib only. Run: python3 main.py
It writes the recipe to entry.txt in MAKEFUN_OUTPUT_DIR, or next to
this script when that variable is absent.
"""

import os
import sys

RECIPE = """NASI GORENG KAMPUNG
One Perfect Dish — an Indonesian recipe for 2 servings
Prep 10 minutes | Cook 10 minutes | Serves 2

Nasi goreng kampung is the fried rice Indonesia cooks at home when
nothing fancy is in the fridge and dinner still has to taste like
something. Day-old rice, a hot wok, a spoonful of shrimp paste, and
sweet soy sauce turning everything glossy and caramel-brown. It is
smoky, a little spicy, deeply savoury, and it comes together in
fifteen minutes. This is the one to cook tonight.

INGREDIENTS

For the rice:
- 400 g cold cooked rice, day-old if possible (about 2 large bowls)
- 2 eggs
- 100 g cooked chicken, shredded (ayam suwir), or 2 bakso, sliced
- 3 tablespoons kecap manis (sweet soy sauce)
- 1 tablespoon light soy sauce
- 1 teaspoon sugar
- 1/2 teaspoon salt, plus more to taste
- 2 tablespoons cooking oil

For the bumbu halus (spice paste):
- 4 shallots (bawang merah), peeled
- 3 garlic cloves (bawang putih), peeled
- 3 red bird's eye chillies (cabai rawit), stems removed
- 1 teaspoon toasted shrimp paste (terasi bakar)
- 1/2 teaspoon ground white pepper

To serve:
- Crispy fried shallots (bawang goreng)
- 1/2 cucumber, sliced
- 1 tomato, cut into wedges
- A small handful of prawn crackers (kerupuk)

METHOD

1. Prep the paste. Pound or blend the shallots, garlic, chillies and
   terasi into a coarse paste. A little texture is good — this is
   kampung style, not a smooth restaurant sauce.
2. Loosen the rice. Break up any cold-rice clumps with wet hands so
   every grain is separate. Rice straight from the fridge fries
   better than warm rice, which turns to mush in the wok.
3. Fry the eggs. Heat half the oil in a wok over high heat. Scramble
   the eggs quickly, breaking them into ribbons, then lift them out
   and set aside. Thirty seconds is enough.
4. Bloom the bumbu. Add the rest of the oil, turn the heat back up,
   and fry the spice paste for about 2 minutes, stirring constantly,
   until it darkens a shade and smells intensely fragrant. This is
   the moment the whole kitchen starts to smell like Indonesia.
5. Add the chicken. Toss in the shredded chicken (or sliced bakso)
   and stir for 1 minute so it picks up the paste.
6. Fry the rice. Add the rice and toss hard, pressing it against the
   hot wok so the grains toast at the edges. Pour in the kecap manis,
   soy sauce, sugar, salt and white pepper. Keep tossing for 3 to 4
   minutes until every grain is glossy, caramel-brown and flecked
   with paste. The kecap should coat, not pool — if the rice looks
   wet, keep it on the heat another minute. Taste and adjust: more
   kecap for sweetness, more chilli heat if you dare.
7. Finish. Fold the scrambled egg back through the rice and toss
   once more. The rice should be steaming, smoky and dry enough
   that the grains tumble instead of sticking.
8. Serve immediately. Pile onto plates, scatter with bawang goreng,
   and lay the cucumber, tomato and kerupuk alongside. Eat it while
   the wok heat is still in it.

WOK HEI TIPS

- Use the hottest burner you have and do not crowd the wok: two
  servings is the maximum for one batch.
- The rice must be cold and dry. Freshly cooked rice steams, it
  never fries.
- Toast the terasi first — 30 seconds in a dry pan — and the paste
  will taste rounder and less raw.
- If you have a gas flame, let the rice sit untouched for 20 seconds
  at a time so it catches a little char. That smokiness is wok hei,
  and it is the whole point.

Selamat makan — and do not be surprised when the pan is empty before
anyone sits down properly.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
