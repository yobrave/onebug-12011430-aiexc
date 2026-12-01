#!/usr/bin/env python3
"""AI excuse gate: first non-blank line of entry.txt goes to the output dir."""
import json
import sys
from collections import deque
from pathlib import Path

ROOF = 240


def first_line(blob):
    queue = deque(blob.replace("\r", "").split("\n"))
    while queue:
        candidate = queue.popleft().strip()
        if candidate:
            return candidate
    return None


def main():
    root = Path(__file__).resolve().parent
    line = first_line((root / "entry.txt").read_text(encoding="utf-8"))
    if line is None:
        print(json.dumps({"ok": False, "note": "empty"}))
        return 1
    if len(line) > ROOF:
        print(json.dumps({"ok": False, "note": "over roof", "size": len(line)}))
        return 1
    out = Path(os_output_dir())
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"ok": True, "size": len(line)}))
    return 0


def os_output_dir():
    import os
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"


if __name__ == "__main__":
    sys.exit(main())
