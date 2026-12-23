#!/usr/bin/env python3
"""Count ERROR / WARNING / INFO lines in a log file.

I wrote this while practising log troubleshooting. It is simple on
purpose - it only counts lines containing those words.
"""
import argparse
import sys
from collections import Counter

LEVELS = ("ERROR", "WARNING", "WARN", "INFO", "DEBUG")

def analyze(path):
    counts = Counter()
    total = 0
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            total += 1
            upper = line.upper()
            for level in LEVELS:
                if level in upper:
                    # count WARN as WARNING so the report is clean
                    counts["WARNING" if level == "WARN" else level] += 1
                    break
    return total, counts

def main():
    parser = argparse.ArgumentParser(description="Count log levels in a file")
    parser.add_argument("logfile", help="path to the log file")
    args = parser.parse_args()
    try:
        total, counts = analyze(args.logfile)
    except FileNotFoundError:
        print(f"File not found: {args.logfile}")
        return 1
    print(f"Total lines : {total}")
    for level in ("ERROR", "WARNING", "INFO", "DEBUG"):
        print(f"{level:<12}: {counts.get(level, 0)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
