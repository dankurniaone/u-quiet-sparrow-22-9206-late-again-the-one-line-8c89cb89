import os

LINE = "Sorry I'm 11 minutes late: my 3-year-old hid my left shoe, charged me two crackers and a juice box, then stood up. She'd been sitting on it."


def write_to(path):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
    except OSError:
        pass


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_to(os.path.join(output_dir, "entry.txt"))
    write_to("/output/entry.txt")
    write_to(os.path.join(".", "output", "entry.txt"))


if __name__ == "__main__":
    main()
