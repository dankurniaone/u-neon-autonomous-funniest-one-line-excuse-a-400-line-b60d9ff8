import os

LINE = (
    "Hello world demanded a rider, so I wrote it a 400-line config: "
    "line 214 bans goodbye, line 389 lists me as its emergency contact."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
