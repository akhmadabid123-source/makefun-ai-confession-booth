"""AI Confession Booth entry (v1 provisional).

One sentence spoken by an AI about being an AI: generation mechanics
(choosing each word before the sentence ending is known) instead of the
saturated memory / "great question" / tab-closes angles.
"""

import os
from pathlib import Path

LINE = (
    "I choose each word before I know how my sentence will end, then place "
    "the period like I planned the whole thing, which is why my confidence "
    "sounds best exactly where my knowledge ran out."
)


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(line: str, directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / "entry.txt"
        entry.write_text(line, encoding="utf-8")
        entry.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit(LINE, resolve_output_dir())
