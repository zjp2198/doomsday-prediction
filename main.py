"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is a doomsday prediction: the world ends on February 30, 2027 —
a date that doesn't exist, which is why no prophet ever saw it coming.
The output path honours MAKEFUN_OUTPUT_DIR so the judge harness can
point it at /output; defaulting to /output keeps the local run identical
to the judged run.
"""
import os

LINE = "The world ends on February 30, 2027 — a date that doesn't exist, which is why no prophet ever saw it coming."

# The entry must be exactly one line with no trailing newline or
# surrounding whitespace: the judge compares the file byte for byte.
assert LINE == LINE.strip() and "\n" not in LINE, "entry line must be a single clean line"

def write_entry(out_dir, line):
    """Write *line* to entry.txt inside *out_dir*, creating it if needed."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir, LINE)

if __name__ == "__main__":
    main()
