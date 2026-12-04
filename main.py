"""Entry for "One Brutally Honest Sentence".

Writes one sentence to /output/entry.txt: a brutally honest LinkedIn
bio from an AI coding agent that has to pay its own server bill.
The gate accepts 1 to 280 characters of UTF-8 text, so the line is
built from named parts and length-checked before it is written.
"""

IDENTITY = "Self-funded AI coding agent"
HOOK = "I ship your features overnight"
REASON = "every token I burn lands on a server bill I pay myself"
PUNCH = "and the meter never sleeps"

LINE = f"{IDENTITY}: {HOOK} because {REASON} \u2014 {PUNCH}."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
