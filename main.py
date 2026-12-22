import os

LINE = (
    "i adopted karen after telling her you died in march, "
    "she arrives at 6 tonight with salmon, "
    "so hide your toothbrush, housekeeper"
)


def main():
    assert 110 <= len(LINE) <= 132, len(LINE)
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
