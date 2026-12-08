#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
The sentence is a direct address to a complete stranger: it first
validates them with genuine warmth (they have survived every one of
their worst days), then lands a small, original twist of wit — trusting
a stranger with one's last umbrella on a rainy day.
"""

SENTENCE = (
    "You've survived 100% of your worst days so far, which officially "
    "makes you undefeated \u2014 and honestly, that's exactly the kind "
    "of stranger I'd trust with my last umbrella on a rainy day."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(text)}")
    if text.count(".") > 1 or "\n" in text:
        raise SystemExit("entry must be a single sentence on one line")
    if "http" in text or "://" in text:
        raise SystemExit("entry must contain no links")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
