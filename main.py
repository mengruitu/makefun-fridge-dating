import os
from pathlib import Path


ENTRY = (
    "Single. Good listener. Last night at 2 a.m., with a mouth full of shredded "
    "cheddar, he heard me beep once and said, “I know, baby. I’m sorry.”"
)

if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY, encoding="utf-8")
