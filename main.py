"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only. Deterministic: same output every run.
"""
import os

ENTRY_TEXT = "The demo only works if the user is me — on my machine, always true — until the client logged in as herself at 9 a.m. and the app asked who she was."


def main():
    # Kit gate: entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only whitespace, a single line, no trailing newline.
    if not 1 <= len(ENTRY_TEXT) <= 200:
        raise SystemExit(f"entry is {len(ENTRY_TEXT)} chars, kit gate is 1-200")
    if not ENTRY_TEXT.strip() or "\n" in ENTRY_TEXT:
        raise SystemExit("entry must be one non-blank line")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
