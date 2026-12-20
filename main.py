"""Write the one-line entry to entry.txt in OUTPUT_DIR (default /output)."""

import os

ENTRY_LINE = "I've come down with a mysterious allergy to fluorescent lighting and performance reviews."

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

if __name__ == "__main__":
    main()
