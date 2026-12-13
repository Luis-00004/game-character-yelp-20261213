#!/usr/bin/env python3
"""Write the one-line Yelp review entry to /output/entry.txt."""

import sys
from pathlib import Path

LINE = "★☆☆☆☆ I'm his companion: he skipped my entire tragic backstory, then spent ten minutes lovingly looting my corpse down to one bent spoon. Would not party again."


def main() -> int:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
