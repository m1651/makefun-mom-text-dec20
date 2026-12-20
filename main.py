"""Mom Just Learned to Text: The One-Liner (make.fun entry).

Writes a single one-line text message to /output/entry.txt.
"""

import os

LINE = (
    "HI KEVIN don't tell your sister your girlfriend Maya is my "
    "favorite child now. WHY IS SHE TYPING. HOW DO I UNSEND - MOM"
)


def main():
    # Competition limit: a single non-empty line of at most 120 chars.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(path, 0o644)
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("entry.txt", 0o644)


if __name__ == "__main__":
    main()
