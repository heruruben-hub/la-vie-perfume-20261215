#!/usr/bin/env python3
"""Kitchen Perfumery: original inspired-by blend (not a proprietary formula)."""
import os

ENTRY = """Kitchen Perfumery: Inspired-by La Vie Est Belle
Original blend from public notes only: top blackcurrant+pear; heart iris+jasmine+orange blossom; base praline+vanilla+patchouli+tonka.
Make 10.00g (~15% parfum): perfumer's alcohol (or jojoba) 8.50g; blackcurrant 0.15g; pear 0.20g; iris/orris 0.15g; jasmine 0.20g; orange blossom 0.15g; praline accord 0.20g; vanilla 0.25g; patchouli 0.10g; tonka 0.10g. Use cosmetic-grade oils/accords.
Mix: weigh base, then heart, then top into clean glass vial; swirl 1 min; add carrier, cap, shake gently.
Macerate: rest dark/cool 7-14 days, shake daily; rest 24h, then decant to spray bottle. Sweet fruity-floral opening settles to warm gourmand base.
Safety: patch test on inner elbow for 24h before use; stop if irritation occurs.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Wrote {len(text)} chars to {path}")
    print(text, end="")


if __name__ == "__main__":
    main()
