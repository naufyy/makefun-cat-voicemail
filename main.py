#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting: a one-line voicemail greeting recorded by a cat.

Writes the entry text to /output/entry.txt (UTF-8, at most 120 characters).
The greeting is Biscuit's honest confession about the caller's phone,
delivered in the cat's own voice, with the punch landing before the beep.
"""
import os

ENTRY = "Hi, it's Biscuit. I knocked your phone off the table, so leave a message and I'll pretend I didn't."

def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
