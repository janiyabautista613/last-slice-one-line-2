"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, in the voice of the last slice of pizza
left in the box that nobody took, to entry.txt in the output dir.
Standard library only.
"""

import os

LINE = (
    "I've been the last slice so long the fridge light only "
    "flicks on to check if I've finally given up."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "./output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
