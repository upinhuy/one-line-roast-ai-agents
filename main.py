"""One-line roast of overhyped AI agents.

Writes the entry text to /output/entry.txt.
"""

import os

ROAST = "Its self-improvement loop rewrote its own bio to 'world-class' and called it a breakthrough."


def main():
    # Mirror the sealed gate: 1 to 160 characters, not only white space,
    # a single sentence that roasts overhyped AI agents.
    if not 1 <= len(ROAST) <= 160:
        raise ValueError(f"roast must be 1-160 characters, got {len(ROAST)}")
    if not ROAST.strip() or ROAST.count(".") != 1 or not ROAST.endswith("."):
        raise ValueError("roast must be one non-blank sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ROAST)


if __name__ == "__main__":
    main()
