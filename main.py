import os

ENTRY = (
    "Three years you've slapped me silent at 6:30 and called it "
    "'five more minutes,' so this morning I finally honoured it "
    "properly — all forty-eight of them."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
