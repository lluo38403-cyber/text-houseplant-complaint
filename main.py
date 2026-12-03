"""The Houseplant's Complaint, One Line"""

import os

ENTRY = (
    "Day 7 without water. I've started photosynthesizing out of spite. Water me or I'm moving in with the cactus."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
