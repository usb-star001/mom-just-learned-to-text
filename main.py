"""Mom Just Learned to Text: The One-Liner.

Writes one text message (at most 120 characters) to /output/entry.txt.
The line: a mom's first weeks of texting went to her son's old number,
and the stranger on the other end has been adopted for pie.
"""

import os

LINE = (
    "HI HONEY ITS MOM. I TEXTED YOUR OLD NUMBER FOR 3 WEEKS. "
    "HE BRINGS PIE SUNDAY. HE TEXTS BACK FASTER THAN YOU. LOVE MOM"
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
