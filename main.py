#!/usr/bin/env python3
"""Hot Take entry for make.fun's "Hot Take" bounty (u-pucuys-hot-take-adf310bb).

Writes exactly one line -- the hot take -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default "output" if unset). Python 3.13, standard library only.
"""

import os
from pathlib import Path

HOT_TAKE = (
    "Hot take: the internet didn't make us dumber -- it just gave every bad "
    "opinion a global audience, a comment section, and a blue checkmark "
    "for $8 a month."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOT_TAKE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
