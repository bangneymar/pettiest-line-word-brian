import os
from pathlib import Path

LINE_PART_A = "Word underlined my own name in red for six years, "
LINE_PART_B = "then autocorrected it to 'Brian' in the email where I introduced myself."
LINE = LINE_PART_A + LINE_PART_B


def write_entry(text, out_dir):
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main():
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = write_entry(LINE, out_dir)
    print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
