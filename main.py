"""Write the office microwave rule to /output/entry.txt with a local fallback."""

from pathlib import Path

ENTRY_TEXT = "Please rehome any mystery leftovers by Friday—the microwave isn’t a long-term care facility."


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().with_name("entry.txt")
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
