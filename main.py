"""Write the one-line cron confession to entry.txt (1-140 chars).

The excuse: a month redefined as sixty seconds, so the
monthly job fires every minute and this apology is #1,440 today.
"""

import os
from pathlib import Path

ENTRY = (
    "In my defense, I did schedule it monthly — I just defined "
    "a month as sixty seconds, so this is apology #1,440 today."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
