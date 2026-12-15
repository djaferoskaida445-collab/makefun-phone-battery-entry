"""What Your Phone Battery Really Thinks of You Wins — one entry line for the make.fun bounty (25 words or fewer)."""

from pathlib import Path

ENTRY = "3% left, and you spent me on 47 minutes of 'watch till the end' videos — congratulations, the end is me, dying in a rideshare."


def main() -> None:
    assert len(ENTRY.split()) <= 25
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
