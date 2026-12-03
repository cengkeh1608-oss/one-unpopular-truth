import os
import sys

ENTRY = "You've paid $40 a month for two years to a gym you've visited nine times."


def check_gate(text):
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not (1 <= len(text) <= 200):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def main():
    if not check_gate(ENTRY):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
