"""One Line to Your Boss You'd Never Send.

Writes one line, the message typed and deleted, to
/output/entry.txt. Pure standard library, deterministic: the same
line every run. Gate: 1-200 characters, single line, UTF-8, not
whitespace-only.
"""

import os

LINE = (
    "You call us 'family' every Friday at 5, right before assigning "
    "unpaid weekend work \u2014 my actual family feeds me first, then "
    "asks me to carry a sofa up three flights."
)


def main():
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200"
    assert LINE.strip(), "entry must not be whitespace-only"
    assert "\n" not in LINE, "entry must be a single line"
    # No trailing newline: the file holds exactly the line, nothing else.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: what lands on disk is exactly the unsent message —
    # Friday at 5, the unpaid weekend, and the sofa up three flights.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
