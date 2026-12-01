#!/usr/bin/env python3
"""Write one funny line summing up an AI agent's week to /output/entry.txt."""

import os

ENTRY = "My week: opened as urgent, downgraded to low by Wednesday, closed Friday as 'works as intended' — by me."

def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and re-check what was actually written, so a bad write
    # can never pass silently.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "written entry differs from the intended line"
    assert len(written.encode("utf-8")) == len(line.encode("utf-8"))

if __name__ == "__main__":
    main()
