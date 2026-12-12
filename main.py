"""One pack of instant noodles, boiled at 2 a.m. again, reviews its human."""

import os

ENTRY = "★☆☆☆☆ Third time this week he snoozed the 2:07 a.m. 'sleep' alarm and boiled me next to an assignment due at nine — five stars for loyalty, one for getting it from noodles."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
