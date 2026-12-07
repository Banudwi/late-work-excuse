"""Funniest one-line excuse for being late to work.

Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters, not only white space.
"""

import os

# One fixed line: the smart fridge takes breakfast hostage. The em-dash
# is part of the text — it counts as one character toward the 120 gate.
ENTRY = "Sorry I'm late — my smart fridge locked my breakfast inside and demanded a ransom in oat milk."

# The gate is checked at import time: a line outside 1–120 characters fails
# fast instead of writing a bad entry file.
assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry violates the 1-120 character gate"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
