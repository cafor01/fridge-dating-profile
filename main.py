#!/usr/bin/env python3
"""Fridge Dating Profile — writes one funny line to /output/entry.txt"""

import os
from pathlib import Path

LINE = "My owner is a loyal homebody who saves one of their three cheeses for guests who never come and calls the furry one 'aged.'"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()