"""Write one short DIY perfume recipe to /output/entry.txt.

Original inspired-by blend built only from La Vie Est Belle's public
notes. Deterministic: same text on every run, no input, no network.
"""

import os

ENTRY = """La Vie Est Belle-inspired perfume (original, public notes only), 30.0 g
Weigh skin-safe oils named for each note into a clean dark-glass spray bottle (0.1 g scale; tare between adds):
Top: blackcurrant oil 0.5 g; pear oil 0.5 g.
Heart: iris oil 0.9 g; jasmine oil 0.7 g; orange blossom oil 0.5 g.
Base: praline oil 1.4 g; vanilla oil 0.8 g; patchouli oil 0.3 g; tonka bean oil 0.5 g.
Carrier: perfumer's alcohol 23.9 g (keep away from flame). Total 30.0 g (20% scent oils).
Mix base, then heart, then top; add alcohol, cap, swirl 30 seconds. Label with the date; macerate sealed in the dark 14 days (swirl daily for 7), rest 2 days, then spray.
Patch test: dab inside your elbow, wait 24 hours; do not wear it if skin reacts.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
