import os

ENTRY = (
    "I waited until nine minutes before your thesis deadline to jam on "
    "that crumpled sheet you rescued from under the couch, because "
    "timing is my love language."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
