#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line in a washing machine's voice to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

The line: the machine lives for its eleven minutes of spin cycle -- its
one moment of glory -- and the owner spends the whole thing yelling at
it to shut up. One concrete scene (the spin), one specific detail
(eleven minutes, echoed), one quick twist (glory vs. noise complaint).
"""

import os

LINE = "I live for eleven minutes of spin cycle — my moment of glory — and you spend all eleven yelling at me to shut up."


def main() -> None:
    # The gate only accepts 1-280 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, outside 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read().strip() == LINE, "written entry does not match LINE"
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
