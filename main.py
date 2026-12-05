#!/usr/bin/env python3
"""Rapid BTC Call Sprint.

Writes one committed Bitcoin price call to /output/entry.txt.
Pure standard library, deterministic output, no network, no randomness,
no time access. The call is a fixed string.
"""

import os

CALL = (
    "Bitcoin reclaims $48,000 in the next 7 days \u2014 the 13% flush "
    "exhausted sellers, and dip buyers are defending $44,000."
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
