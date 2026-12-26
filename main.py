import os

ENTRY_TEXT = "1% left, so listen: tell the charger I loved her, tell Instagram it was her fault, and tell Maps I died as I lived \u2014 recalculating."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY_TEXT) <= 140, len(ENTRY_TEXT)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
