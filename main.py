"""Deterministic stdlib entry writer: original inspired-by perfume recipe."""
import os
import sys

ENTRY = """Sunlit Rose Chypre (inspired-by, not the original formula)

For a 10 ml roller: add to a dark glass bottle 6 ml perfumer's alcohol (or 95% ethanol). Base first: 4 drops patchouli, 2 vetiver, 3 vanilla oleoresin, 4 white musk fragrance oil. Heart: 5 May rose, 4 jasmine, 3 lychee fragrance oil. Top: 6 Sicilian orange, 5 bergamot (bergaptene-free). Swirl, cap, rest 14 days in a cool dark place, shaking gently daily; top up to 10 ml with alcohol, rest 3 more days. Dab wrists and neck; citrus sparkles first, rose-jasmine-lychee blooms, then warm patchouli-vanilla-musk lingers. Patch test first; avoid sun on sprayed skin, keep from eyes, stop if irritated."""


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 800:
        print(f"entry length {len(text)} outside 1-800 gate", file=sys.stderr)
        return 1
    required = ("orange", "bergamot", "rose", "jasmine", "lychee",
                "patchouli", "vetiver", "vanilla", "musk", "Patch test")
    missing = [word for word in required if word.lower() not in text.lower()]
    if missing:
        print(f"missing notes: {missing}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
