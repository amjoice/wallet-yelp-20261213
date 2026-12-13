"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ Would not hold his money again: $12.99/mo for Spanish "
    "lessons, then $58 of 1:47 a.m. tacos he called 'immersion.' "
    "I call it an incident report."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
