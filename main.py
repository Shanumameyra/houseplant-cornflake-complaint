#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one short line: the text message a houseplant sends its owner
after a week without water. Deterministic, no input needed.
"""

LINE = (
    "Day seven without water: I've achieved enlightenment, "
    "the texture of a cornflake, and a grudge. Water me or frame me."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Read-only mount on the grader: nothing else to do.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
