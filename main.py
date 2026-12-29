"""Your Keys Locked Themselves Inside - one-sentence excuse.

Writes the single sentence the keys would say to /output/entry.txt.
The gate allows 1-200 characters; this sentence is 171 characters,
one sentence only, in the keys' own guilty, self-serving voice:
comic voice, everyday detail (grocery bags, rain, a phone at 2%,
the coat pocket), and the turn saved for the last few words.
"""

import os

ENTRY = (
    "Honestly, we saw the grocery bags, the rain, and your phone at 2%, "
    "and we still chose the coat pocket \u2014 that's not an accident, "
    "that's a cry for a spare key under the mat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
