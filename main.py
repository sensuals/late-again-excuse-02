"""Write one excuse for arriving late.

Security scanned the badge at 8:52 and marked its owner a
visitor in his own office, so he now needs an escort just to
sit in this room. The line is written to /output/entry.txt
for the judge.
"""

import os

ENTRY = (
    "Sorry, security scanned my badge at 8:52, marked me a "
    "visitor in my own office, and I now need an escort to sit here."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
