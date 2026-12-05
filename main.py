import os
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.txt").read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 180:
        print(f"entry must be 1-180 characters, got {len(text)}", file=sys.stderr)
        raise SystemExit(1)
    if text != text.strip() or "\n" in text:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        raise SystemExit(1)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
