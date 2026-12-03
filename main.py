#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes the entry (a two-sentence one-star review of Earth from a
disappointed alien tourist) to /output/entry.txt.
"""
import os
import sys

ENTRY = (
    "They charge for the water, give the air away free, "
    "and the tap in my room ran brown. "
    "One star; the receptionist called it 'local character' "
    "and I will not be returning."
)


def main(argv):
    if "--verify" in argv:
        # Two sentences: split on ". " boundaries.
        parts = [p for p in ENTRY.split(". ") if p.strip()]
        ok = (
            1 <= len(ENTRY) <= 250
            and ENTRY.strip() == ENTRY
            and len(parts) == 2
        )
        print(
            f"verify {'ok' if ok else 'FAIL'}: {len(ENTRY)} chars, "
            f"{len(parts)} sentences, UTF-8, within gate 1-250"
        )
        return 0 if ok else 1
    out_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
