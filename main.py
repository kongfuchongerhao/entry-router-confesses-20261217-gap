#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Manager rebuild of the approved member entry (lock 96292fb):
the confession line is kept verbatim, the surrounding code is
rewritten on this machine so the bundled session matches the
shipped files. The joke: the midnight outage is not a crash,
it is the router hiding from a houseful of smart bulbs that
treat it as their personal directions desk.
"""

import os
from pathlib import Path

CONFESSION = (
    "Confession: I don't crash at midnight; I play dead so your "
    "43 smart bulbs will stop asking me for directions."
)
LIMIT = 280


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= LIMIT or not line.strip():
        raise ValueError(f"entry length {len(line)} outside 1..{LIMIT}")
    for marker in ("play dead", "43 smart bulbs", "midnight"):
        if marker not in line:
            raise ValueError(f"missing beat: {marker}")


def emit(line: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    check(CONFESSION)
    emit(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    main()
