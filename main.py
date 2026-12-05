import os
import sys
from pathlib import Path

MAX_CHARS = 180


def load_entry(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        print(f"entry.txt not found beside {path}", file=sys.stderr)
        raise SystemExit(2)


def validate_entry(text):
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}", file=sys.stderr)
        raise SystemExit(1)
    if text != text.strip() or "\n" in text:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        raise SystemExit(1)


def main():
    here = Path(__file__).resolve().parent
    data = load_entry(here / "entry.txt")
    validate_entry(data.decode("utf-8"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
