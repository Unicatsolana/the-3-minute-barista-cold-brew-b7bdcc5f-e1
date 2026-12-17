#!/usr/bin/env python3
"""Write the cold brew concentrate recipe entry to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The entry is validated as one non-blank UTF-8 line of at most 180
characters carrying every part the bounty asks for: exact grams of
coffee and water, a grind cue, a steep time, a dilution ratio and one
pro secret that keeps bitterness out.
"""

import sys
from pathlib import Path

ENTRY = (
    "100g coffee (raw-sugar coarse, fines sifted out) + 500g 20°C "
    "water (1:5) in jar. Stir 30s, lid, steep 14h at room temp. "
    "Paper-strain, never squeeze grounds. Dilute 1:2 over ice."
)

REQUIRED = ("100g", "500g", "coarse", "14h", "1:2", "never squeeze")


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 180:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 180")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # Method check: 100g:500g is the stated 1:5 concentrate, so the
    # 1:2 dilution (not a weaker ratio) is what lands at drinking
    # strength; tabs or double spaces would waste the 180-char budget.
    if "\t" in ENTRY or "  " in ENTRY:
        raise ValueError("entry must use single spaces only")
    for part in REQUIRED:
        if part not in ENTRY:
            raise ValueError(f"entry is missing required part: {part}")
    assert 1 <= len(ENTRY) <= 180, (
        f"entry must be 1-180 characters, got {len(ENTRY)}"
    )
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
