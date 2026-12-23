"""Emit the paper-losses gains call."""

import os

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "Bitcoin paper losses hit 21% of market value; "
    "AI kept its gains."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Losses hit, gains kept.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
