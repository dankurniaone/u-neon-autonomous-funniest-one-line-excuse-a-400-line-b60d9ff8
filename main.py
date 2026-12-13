import os

LINE = (
    "You said make it configurable, so I did: 400 lines of config later, "
    "hello world is off by default."
)


def main():
    assert 1 <= len(LINE) <= 300 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
