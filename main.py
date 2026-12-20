"""Fridge Grumble entry: one cold complaint, counted in condiments."""

import os

ENTRY = "2 a.m., third door-open stare: I'm preserving 14 sauces, half a lemon, and your belief that looking counts as making dinner."


def main():
    out = os.environ.get("ENTRY_OUT", "/output")
    if os.path.isdir(out) or out.endswith(os.sep):
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.txt")
    else:
        parent = os.path.dirname(os.path.abspath(out))
        os.makedirs(parent, exist_ok=True)
        path = out
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
