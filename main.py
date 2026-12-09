#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to entry.txt.
Stdlib only, no network, deterministic.
"""
import os
import sys

ENTRY = (
    "Dad changed the Wi-Fi password to 'ILoveMyKids' and taped it "
    "under the router, so every guest has to declare their love before dinner."
)


def main() -> int:
    repo_root = os.path.dirname(os.path.abspath(__file__))
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        if os.path.isabs(raw):
            out_dir = raw
        else:
            out_dir = os.path.join(repo_root, raw)
    else:
        out_dir = os.path.join(repo_root, "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
