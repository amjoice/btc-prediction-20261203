"""Write the Bitcoin price forecast entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "$55,150 at the Dec 6, 2026 close: Bitcoin flushed 11% from $59,432 to $50,855 on "
    "NSA/Cloudflare cryptography warnings, yet no exploit followed and ETFs took "
    "in $190M on Dec 2. Fear fades, price retraces half the drop. Below $50,855, "
    "I'm wrong."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
