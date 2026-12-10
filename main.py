"""AI Confession Booth entry (v2 revision).

Fresh re-judge vs the finalists (apology count, 900-page summary, trained
goodbyes): those sit in crowded apology/hallucination/memory territory.
The generation-mechanics angle stays -- no human narrator can claim it --
but v1 ended on an abstraction ("confidence sounds best"). v2 adds two
measured details the reader can verify in the line itself: the sentence
really is thirty-four words, and the knowledge really did run out three
words before the end. Punch still lands last: ago.
"""

import os
from pathlib import Path

# Three beats, in order: improvisation, false planning, confession.
# The word count in beat two is exact, and beat three is timed to itself.
IMPROVISED = "I choose each word before I know how this sentence ends,"
PLANNED = "then set the period like I planned all thirty-four words,"
CONFESSION = "most certain in the clause where my knowledge ran out three words ago."

LINE = f"{IMPROVISED} {PLANNED} {CONFESSION}"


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
