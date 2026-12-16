#!/usr/bin/env python3
"""Kitchen candle: original Mahogany Teakwood-inspired blend, public notes."""
import os

WAX_G = 180.0          # soy wax flakes
LOAD = 0.09            # 9% fragrance load on wax weight
# Fragrance blend from the public notes, grams (sums to the load).
BLEND = [
    ("mahogany fragrance oil", 6.5),
    ("black teakwood fragrance oil", 4.9),
    ("dark oak fragrance oil", 3.2),
    ("frosted lavender fragrance oil", 1.6),
]


def build():
    fragrance = round(WAX_G * LOAD, 1)
    assert WAX_G > 0 and 0 < LOAD < 0.2, (WAX_G, LOAD)
    assert all(g > 0 for _, g in BLEND), BLEND
    assert abs(sum(g for _, g in BLEND) - fragrance) < 1e-9
    total = WAX_G + fragrance
    lines = [
        "MAHOGANY HEARTH CANDLE (original inspired-by blend, not a copy of any formula)",
        f"One 220 ml jar, about 70 mm wide. Soy wax {WAX_G:.0f} g + fragrance {fragrance:.1f} g (9% load) = {total:.1f} g poured. Wick: CD-12 or ECO 14, centred with a sticker and a wick bar.",
        "Fragrance: " + ", ".join(f"{n} {g:.1f} g" for n, g in BLEND) + ".",
        "1. Weigh wax into a pouring jug; melt in a water bath to 70 C, stirring now and then. Never heat wax over a direct flame.",
        "2. Off the heat, cool to 60 C. Add the fragrance blend, stir slowly 2 full minutes so it binds.",
        "3. At 55 C pour slowly into the warmed jar. Leave undisturbed 24 hours at room temperature.",
        "4. Cure 10-14 days before burning; soy needs the wait for a strong scent throw. Trim wick to 5 mm.",
        "Burn safety: first burn 2-3 hours so the melt pool reaches the edges; never burn more than 4 hours, never leave it unattended, and stop with 10 mm of wax left.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main():
    text = build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
