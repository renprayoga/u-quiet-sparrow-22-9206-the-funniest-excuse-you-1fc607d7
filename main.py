"""The Funniest Excuse You Overslept With (make.fun entry).

Writes one excuse line, at most 120 characters, to
/output/entry.txt for the program/v1 harness and prints it.
Falls back to a local entry.txt when /output is unavailable.
"""

import os

LINE = (
    "Sorry I'm late: my alarm woke me at six, but my sleep "
    "tracker applauded, so I stayed in bed for an encore."
)


def write_line(path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    # Gate: one UTF-8 line, 1..120 characters, not only whitespace.
    assert "\n" not in LINE and LINE.strip(), "must be one non-empty line"
    assert 1 <= len(LINE) <= 120, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        write_line(os.path.join("/output", "entry.txt"))
    except OSError:
        # Hand-run fallback: same line, beside the script's cwd.
        write_line("entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
