"""Self-incriminating bug-report subject line, assembled from fragments.

The reporter indicts himself before the plea even arrives.
"""
import os
from pathlib import Path

FRAGMENTS = [
    "[BUG] App deleted all my files",
    "seconds after I clicked 'Delete all my files' twice —",
    "please stop obeying me quite so literally.",
]


def subject_line():
    line = " ".join(fragment.strip() for fragment in FRAGMENTS)
    assert "\n" not in line and len(line) <= 140, len(line)
    return line


def main():
    line = subject_line()
    candidates = []
    if Path("/output").is_dir():
        candidates.append(Path("/output/entry.txt"))
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        candidates.append(Path(env) / "entry.txt")
    candidates.append(Path("entry.txt"))
    candidates[0].parent.mkdir(parents=True, exist_ok=True)
    candidates[0].write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
