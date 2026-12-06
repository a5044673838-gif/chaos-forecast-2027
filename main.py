"""Write the 2027 chaos forecast entry to entry.txt.

The entry is one line forecasting how chaotic the 2027 economic crisis
will be: concrete prices, a concrete rate, and a concrete queue.
No trailing newline is written, so the file's character count is
exactly the entry line's character count.
"""

import os

ENTRY = (
    "2027: bread $12 a loaf, mortgages at 14%, and the free-lunch line "
    "outside your kid's school wraps around the block twice."
)


def main() -> None:
    # Self-check against the sealed gate before writing: one line,
    # 1-140 characters, not only whitespace.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
