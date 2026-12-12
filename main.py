import os

LINE = (
    "Restart required to install updates: I waited politely through lunch, "
    "then chose the second your 40 unsaved tabs became a filing system and "
    "'Remind me later' started meaning four minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
