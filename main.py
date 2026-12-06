from pathlib import Path

LINE = (
    "I opened 47 tabs for 'pubic announcement': one found 'public,' "
    "the other 46 are choosing between an apology, a lawyer, and "
    "witness protection."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
