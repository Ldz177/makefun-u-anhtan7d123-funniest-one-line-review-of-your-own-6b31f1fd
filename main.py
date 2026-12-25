#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 (make.fun entry).

Writes the final one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: no network, no randomness.
"""
import os

ENTRY = (
    "Two and a half stars: I spent 2026 wanting to be chosen, then cried "
    "at 8:04 p.m. when my cat Miso picked my lap over her $89 heated bed."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert 90 <= len(ENTRY.encode("utf-8")) <= 165, "entry must be 90-165 bytes"
    assert ENTRY.strip(), "entry must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
