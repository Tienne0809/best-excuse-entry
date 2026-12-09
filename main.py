"""Best Excuse Wins — one killer excuse for missing a deadline.

The program writes a single sentence to /output/entry.txt.
The line is deterministic: the same text on every run.
"""

import os

EXCUSE = (
    "I was three minutes from done when the power cut took the file, "
    "my autosave, and most of my will to live."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
