"""Phone Dies at 1%: One-Line Joke Contest (make.fun).

Writes one joke line (<=140 chars) to /output/entry.txt.
"""

import os

LINE = "At 1%, I'm not low on battery—I'm spending my life to text you back."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
