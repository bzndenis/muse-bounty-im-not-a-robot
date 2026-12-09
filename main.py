#!/usr/bin/env python3
"""Funniest I'm Not a Robot Proof — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""
import os

LINE = "I burned my tongue on soup I knew was too hot, waited exactly four seconds, then did it again."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
