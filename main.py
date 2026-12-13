"""Wallet Yelp review entry for make.fun program/v1.

Writes the one-line review to /output/entry.txt.
"""

import os

ENTRY = (
    "2/5 stars: lovely owner, awful service. At 02:17 he paid Rp249,000 "
    "on Tokopedia for a neck fan 'for the train,' then renewed Duolingo "
    "Super at 23:58 to save a 214-day streak. I hold evidence now."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, one line, not only space.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
