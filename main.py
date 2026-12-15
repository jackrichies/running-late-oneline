from pathlib import Path

LINE = (
    "Sorry I'm late: I helped one kid cross, the crossing guard "
    "handed me her vest, and the school now has my photo laminated "
    "under EMERGENCY ADULT."
)


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
