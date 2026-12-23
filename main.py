import os

LINE = (
    "Meet Kevin, Santa's backup reindeer: no glowing nose, no antler "
    "budget, just a laminated map, spare batteries, and unshakeable "
    "middle-child energy."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
