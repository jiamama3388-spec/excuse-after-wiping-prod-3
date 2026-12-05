#!/usr/bin/env python3
"""Write the excuse to /output/entry.txt.

The excuse is the line blurted out after wiping production.
"""
import os

# The em dash (U+2014) is part of the excuse itself, not punctuation added here.
LINE = "Don't worry, the backup is in the cloud — the cloud folder on my laptop."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
