import os

SENTENCE = "Today I'll be in bed by ten tonight, I tell myself over the first sip of coffee, knowing I'll still be scrolling at midnight with the charger pulled tight across my pillow."


def validate(text):
    """Raise a clear error unless text is a single valid sentence."""
    if not isinstance(text, str):
        raise ValueError("Entry text must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must contain no newline characters")
    if not text.endswith("."):
        raise ValueError("Entry text must end with a single sentence-ending period")
    if text.count(".") != 1:
        raise ValueError(
            "Entry text must contain exactly one period, at the very end "
            "(found {})".format(text.count("."))
        )
    length = len(text)
    if not (150 <= length <= 200):
        raise ValueError(
            "Entry text must be 150-200 characters (gate allows 1-240); "
            "got {}".format(length)
        )
    return length


def output_path():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = ["/output/entry.txt", os.path.join(repo_dir, "output", "entry.txt")]
    for path in candidates:
        dir_ = os.path.dirname(path)
        try:
            os.makedirs(dir_, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(SENTENCE)
            return path
        except OSError:
            continue
    raise OSError("Neither /output nor ./output is writable")


def main():
    length = validate(SENTENCE)
    path = output_path()
    print("Wrote {} ({} characters)".format(path, length))


if __name__ == "__main__":
    main()
