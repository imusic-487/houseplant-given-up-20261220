import os

LINE = "Three weeks forgotten, then drowned with an apology. Save it. I'm done pretending this hallway counts as sunlight."


def main():
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append("entry.txt")

    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate path")


if __name__ == "__main__":
    main()
