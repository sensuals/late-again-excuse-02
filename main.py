"""Write one excuse for arriving late.

He helped the driver fold the ramp on his 8:52 bus; the
driver thanked him, closed the doors, and drove his empty
seat to work without him. The line is written to
/output/entry.txt for the judge.
"""

import os

ENTRY = (
    "I helped the driver fold the ramp on my 8:52 bus, he thanked me, "
    "closed the doors, and drove my empty seat to work."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
