import os

# The printer's excuse: it did not jam by accident, it jammed on cue.
# One line only, first person, punchline last: timing is the grudge.
ENTRY = (
    "I waited until nine minutes before your thesis deadline to jam on "
    "that crumpled sheet you rescued from under the couch, because "
    "timing is my love language."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
