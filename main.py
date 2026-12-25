"""Write the toaster's one-line excuse entry."""

import os
from pathlib import Path

EXCUSE = (
    "I heard you promise pancakes if the toast came out black again. "
    "I turned down 50 cents. At 7:03 the twins made it a dollar."
)
LIMIT = 160


def write_entry() -> Path:
    if not EXCUSE or len(EXCUSE) > LIMIT:
        raise ValueError("excuse must fit the one-line limit")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"{len(EXCUSE)} chars: {EXCUSE} -> {written}")
