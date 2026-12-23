"""Write one text from an empty desk mug at 3 PM."""

import os

# One clean joke: the mug and its owner are both fading at 3 PM, and
# the refill is framed as the fix before a workplace performance plan.
TEXT = (
    "3pm check-in from your mug: i'm empty, you're fading, and "
    "we're both calling this 'fine.' refill me before i put us "
    "on a performance plan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
