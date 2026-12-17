"""Houseplant's One-Line Complaint: a text after a week without water."""

import os

TEXT = (
    "Day seven without water: I have updated my will - the cactus gets "
    "everything, you get one dramatic leaf, dropped at your feet."
)


def deliver(text):
    folder = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    print(deliver(TEXT))
    print(TEXT)
