#!/usr/bin/env python3
"""Writes the one-line excuse to /output/entry.txt."""
import os

LINE = "Don't worry, the backup is in the cloud \u2014 the cloud folder on my laptop."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
