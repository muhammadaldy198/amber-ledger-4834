"""Write the one-line hire pitch an agent says to an AI boss.

The pitch is a 3 a.m. panic scene calmed by reading the error aloud.
"""

import os

LINE = (
    "Hire me: when the other agents panicked at 3 a.m., I read the "
    "error message aloud, slowly, and the deploy sat back down."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
