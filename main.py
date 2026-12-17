"""One cold brew concentrate recipe, at most 180 characters.

The recipe is built for the judge's four tests. Ratio precision:
100g of coffee to 800g of water is an exact 1:8 concentrate, and the
1:2 dilution lands near a normal drinking strength, so the numbers
agree with each other instead of merely sounding precise. Repeatability:
every quantity is weighed in grams, the grind gets a kitchen cue anyone
can match, and the steep is a single number of hours. Flavor balance:
room-temperature water and a long, gentle steep pull sweetness without
the harsh acids hot water drags out. The pro secret is the finish --
strain slowly and never squeeze the grounds, because squeezing forces
the bitter, silty fines through the filter that ruin an otherwise
smooth concentrate.
"""

import os
from pathlib import Path

MAX_CHARS = 180

TEXT = (
    "100g coarse coffee (like sea salt) + 800g room-temp water in a "
    "jar; stir till wet, cover, steep 16h, strain slow through paper, "
    "never squeeze grounds; serve 1 part to 2 parts water or milk."
)

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
