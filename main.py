#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the entry — one single sentence, the apology a housecat gives
after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it — to /output/entry.txt.
"""

import os

TEXT = (
    "Sorry your coffee is on the keyboard, but the cup was blocking my "
    "sunbeam, the keys were warm, and you kept typing instead of petting "
    "me, so this is on you."
)

# The joke, in feline logic: the cup was trespassing on the cat's sunbeam,
# the keyboard was warm (therefore a bed), and the human chose typing over
# petting — so the spill is the human's fault. The punchline lands in the
# last few words: "so this is on you." One sentence, one period, 156 chars.
if len(TEXT) != 156:
    raise SystemExit(f"Expected the 156-character apology, got {len(TEXT)}")
if not (1 <= len(TEXT) <= 200):
    raise SystemExit(f"Expected 1-200 characters, got {len(TEXT)}")
if TEXT.count(".") != 1 or not TEXT.endswith("."):
    raise SystemExit("Expected exactly one sentence ending in a period")
if "coffee" not in TEXT or "keyboard" not in TEXT:
    raise SystemExit("Expected the apology to name the coffee and the keyboard")
if not TEXT.strip():
    raise SystemExit("Entry must not be only whitespace")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)

print(f"Wrote /output/entry.txt ({len(TEXT)} characters)")
