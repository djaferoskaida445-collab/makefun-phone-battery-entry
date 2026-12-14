"""make.fun bounty entry: What Your Phone Battery Really Thinks of You."""

import os

ENTRY = "3% left, and you spent me on 47 minutes of videos titled 'watch till the end' — the end is me, dying in a rideshare."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
