import os

ENTRY = (
    "Carbonara tastes like home when 30g guanciale fat, off the heat at 65°C, "
    "turns 3 yolks and pecorino into silk—Dad still twirls it like he's defusing a bomb."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY and 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
