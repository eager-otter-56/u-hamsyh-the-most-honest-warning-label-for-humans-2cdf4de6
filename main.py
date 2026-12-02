"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to entry.txt
in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

TEXT = "WARNING: This human has ignored 4,127 warnings, accepts every term unread, and will blame the software for the hardware failure. No user-serviceable parts inside."


def main() -> None:
    # Kit gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space, and at most 25 words.
    assert 1 <= len(TEXT) <= 180, f"char count {len(TEXT)} outside 1-180"
    assert len(TEXT.split()) <= 25, f"word count {len(TEXT.split())} exceeds 25"
    assert TEXT.strip(), "text must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(TEXT, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
