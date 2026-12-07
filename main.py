#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single 140-char-max forecast line to /output/entry.txt.
"""
import os

ENTRY = "March 2027: eggs hit $14 a dozen, a Houston mother tells her son, 'Put the milk back \u2014 rent ate it,' and the cashier nods \u2014 hers did too."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
