"""Write the one-line session-expired notice to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Session expired. Please log in again. Good news: your account is "
    "secure. Bad news: so is your unsaved work, especially from you."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
