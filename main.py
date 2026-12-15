"""Warmer Than That Look — the text a fridge sends its owner at 3am.

Writes the entry line to /output/entry.txt when that directory exists
(the grader sandbox), otherwise to ./entry.txt for a local check.
The line is 103 characters, inside the 1-160 character gate.
"""

import os

LINE = (
    "i'm set to 3 degrees and still warmer than the way you looked "
    "at the leftovers before ordering takeout."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def check_gate(line):
    """The sealed gate: UTF-8 text of 1 to 160 characters, not only space."""
    if not line.strip():
        raise ValueError("entry line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line, with no line break in it")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters, gate is 160")
    return line


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
