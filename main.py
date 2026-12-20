#!/usr/bin/env python3
"""One-line funniest excuse for calling in sick."""
import os
from pathlib import Path

ENTRY = (
    "Can't come in: I sneezed so hard my soul left my body, "
    "and it's now demanding sick pay before it clocks back in."
)


def main() -> None:
    # Gate guard: exactly one line, at most 160 characters.
    assert "\n" not in ENTRY and 0 < len(ENTRY) <= 160, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character one-line excuse to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
