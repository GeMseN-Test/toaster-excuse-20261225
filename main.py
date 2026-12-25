import os

LINE = (
    "I heard you promise pancakes if the toast came out black again. "
    "I turned down 50 cents. At 7:03 the twins made it a dollar."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry line length {len(LINE)} out of range"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(entry_path, 0o644)
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
