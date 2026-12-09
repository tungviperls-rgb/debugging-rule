"""The One-Sentence Debugging Rule.

Writes a single-sentence debugging rule to /output/entry.txt.
The rule names one real trap (the Heisenbug: a bug that vanishes when
you add a print statement) and one concrete action usable today
(run the failing test 100 times with pytest --count=100).
"""

import os

ENTRY = (
    "When a bug vanishes the moment you add a print statement, "
    "stop adding prints \u2014 it's a race condition, so run the failing "
    "test 100 times with `pytest --count=100` until it fails without your prints."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
