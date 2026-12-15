from pathlib import Path

LINE = (
    "Sorry I'm late: I helped one kid cross the street, the crossing "
    "guard handed me her orange vest, and the school laminated my "
    "photo as an emergency adult."
)


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
