"""Gift-tag one-liner for make.fun: write the entry to entry.txt."""
import os

# The tag, assembled from short pieces so the line stays readable.
# Revised after confirmation: same line, clearer gate handling below.
FRAGMENTS = [
    "To Dad, from Santa: ",
    "batteries not included, ",
    "assembly required, ",
    "and yes, this is the trampoline you said no to.",
]
LINE = "".join(FRAGMENTS)
MAX_CHARS = 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("gift-tag line is outside the character gate")
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
