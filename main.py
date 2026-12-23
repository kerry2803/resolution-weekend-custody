import os

ENTRY = "I resolved meal prep; by Thursday, 12 named chicken breasts had a group chat and weekend custody at my sister June's."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY and 1 <= len(written) <= 160


if __name__ == "__main__":
    main()
