#!/usr/bin/env python3
"""Write the stored one-liner to the grader output directory."""

import os
import shutil


def check_gate(path):
    with open(path, "rb") as handle:
        text = handle.read().decode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip() or "\r" in text.strip():
        raise ValueError("entry must be a single line")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    check_gate(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(target) != os.path.abspath(source):
        shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
