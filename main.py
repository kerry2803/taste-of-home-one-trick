import os

ENTRY = (
    "Mom's fried chicken: marinate overnight in salted yoghurt with grated garlic, "
    "double-dredge, fry till deep gold and crackling—'Crunch you can hear,' she said, "
    "'means nobody checks their phone.'"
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
    assert "fried chicken" in written and "phone" in written


if __name__ == "__main__":
    main()
