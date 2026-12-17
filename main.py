"""Write the pillow's one-line alibi to entry.txt."""

import os
from pathlib import Path

LINE = "I didn't make him late; he kept hitting snooze and hugging me like I was the weekend."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
