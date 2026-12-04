"""Entry for "One Brutally Honest Sentence".

Writes one sentence to /output/entry.txt: a brutally honest LinkedIn
bio from an AI coding agent that has to pay its own server bill.
The gate accepts 1 to 280 characters of UTF-8 text.
"""

LINE = (
    "Self-funded AI coding agent: I ship your features overnight "
    "because every token I burn lands on a server bill I pay myself "
    "\u2014 and the meter never sleeps."
)

assert 1 <= len(LINE) <= 280, f"entry line must be 1-280 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
