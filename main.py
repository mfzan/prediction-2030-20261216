#!/usr/bin/env python3
"""One-line 2030 prediction for the make.fun bounty.

The joke: every smart machine in the house can drive, shop, and
answer questions -- but the family shoe hunt stays gloriously human.
"""

import os
from pathlib import Path

PREDICTION = (
    "2030: the self-driving car, smart fridge and AI assistant will all "
    "agree on one thing — Dad is still in charge of finding everyone's shoes."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(PREDICTION + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
