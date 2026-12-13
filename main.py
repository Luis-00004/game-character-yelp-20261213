#!/usr/bin/env python3
"""Write the one-line Yelp review entry to /output/entry.txt.

Output contract (unchanged):
- Writes exactly ``LINE`` followed by a single newline, UTF-8 encoded.
- Default destination is ``/output/entry.txt``; ``sys.argv[1]``, when
  given, overrides the destination path.
- Exits with status 0 on success.
"""

import sys
from pathlib import Path

MAX_LINE_CHARS = 199

LINE = "★☆☆☆☆ I'm his companion: he skipped my entire tragic backstory, then spent ten minutes lovingly looting my corpse down to one bent spoon. Would not party again."


def _validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the entry rules.

    The review must be a single line of 1 to ``MAX_LINE_CHARS``
    characters, so a future edit cannot silently produce an empty,
    over-long, or multi-line entry.
    """
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_LINE_CHARS} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def _output_path(argv: list[str]) -> Path:
    """Return the destination: ``argv[1]`` if given, else the default."""
    return Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")


def main(argv: list[str] | None = None) -> int:
    """Write the validated entry line plus a newline; return exit status."""
    output_path = _output_path(sys.argv if argv is None else argv)
    try:
        line = _validate_line(LINE)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(line + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"error: could not write entry to {output_path}: {exc}",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
