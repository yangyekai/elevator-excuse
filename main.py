"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes one original funny sentence (at most 140 characters), the excuse an
elevator gives for stopping between floors, to /output/entry.txt.
"""

import os

LINE = (
    "We're not stuck, I just stopped between floors to give your "
    "life choices the same indecision you give me every morning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
