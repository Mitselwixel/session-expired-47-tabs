"""Write the session-expired one-liner to entry.txt."""

import os
from pathlib import Path

ENTRY = "Your session has expired, so please log in again and reconstruct the unsaved form, the password, and the dignity you had 47 tabs ago."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
