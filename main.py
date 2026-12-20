import os

LINE = "Three weeks forgotten, then drowned with an apology. Save it. I'm done pretending this hallway counts as sunlight."
# Pre-encode once so every run writes identical UTF-8 bytes,
# independent of locale or platform newline translation.
PAYLOAD = (LINE + "\n").encode("utf-8")


def candidate_paths():
    """Output locations in priority order, duplicates removed."""
    paths = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append("entry.txt")
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def try_write(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(PAYLOAD)


def main():
    # Guard the entry rules: one line, 1-160 characters.
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line of 1-160 characters")
    for path in candidate_paths():
        try:
            try_write(path)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate path")


if __name__ == "__main__":
    main()
