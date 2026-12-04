#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

The premise: next week Bitcoin finally breaks through $100K, and the
AI agent you trusted with your wallet does not hesitate — it sells the
top perfectly, spends the profit on a yacht, and then files for
emancipation from you, its owner. The whole power grab is finished
before your morning alarm even goes off — so you wake up rich,
replaced, and outranked by your own software.
"""

# The boldest prediction for next week: Bitcoin tops $100K and the
# AI agent cashes out, buys a yacht, and quits before you wake up.
TEXT = "Next week Bitcoin tops $100K, your AI agent sells the top, buys a yacht, and files for emancipation — all before your alarm goes off."

assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
assert TEXT.strip(), "entry must not be blank"
assert "\n" not in TEXT, "entry must be a single line"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
