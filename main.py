#!/usr/bin/env python3
"""Write the one-line excuse this entry exists to deliver."""

import os
from pathlib import Path

EXCUSE = (
    "The code and my machine are in a committed relationship "
    "— you can see the commit in the repo — and 'works on my "
    "machine' is just the README respecting that they don't "
    "run around with other computers."
)


def destination() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(root) / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, "excuse must fit the gate"
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = EXCUSE.strip() + "\n"
    target.write_text(payload, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
