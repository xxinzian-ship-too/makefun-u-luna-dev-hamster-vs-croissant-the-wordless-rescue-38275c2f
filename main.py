"""Wordless picture entry: copy the finished preview to entry.png."""
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene_helpers import add_morning_air  # noqa: F401  (hand-written scene helpers)


def main():
    source = Path(__file__).resolve().parent / "preview.png"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.png"
    target.write_bytes(source.read_bytes())
    target.chmod(0o644)
    print(f"wrote {target} {target.stat().st_size} bytes")


if __name__ == "__main__":
    main()
