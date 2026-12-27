import os
from pathlib import Path

def main():
    # Judge reads $MAKEFUN_OUTPUT_DIR/entry.txt; write exact bytes, no trailing newline.
    text = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)

if __name__ == "__main__":
    main()
