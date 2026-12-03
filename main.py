"""The houseplant's complaint: day 7 without water."""

ENTRY = "Day 7 without water. I've started photosynthesizing out of spite. Water me or I'm moving in with the cactus."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY + "\n"
    # Nineteen words: safely inside the twenty-word gate.
    assert len(ENTRY.split()) <= 20, "entry over the word limit"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
