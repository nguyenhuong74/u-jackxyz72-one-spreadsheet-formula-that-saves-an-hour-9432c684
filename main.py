"""Write a one-formula spreadsheet guide to /output/entry.txt."""

import os

ENTRY = """One Formula That Cleans a Messy Email List (Google Sheets)

Paste in C2:
=IFERROR(LET(x,MAP(A2:A100,LAMBDA(v,LOWER(TRIM(v)))),SORT(UNIQUE(FILTER(x,LEN(x)>0)))),"")

Example - A2:A6 input:
"  Ana@Example.com "
bob@example.com
ANA@example.com
(blank)
" cara@example.com "

Result in C2:C4:
ana@example.com
bob@example.com
cara@example.com

When to use: before importing hundreds of form sign-ups - it trims spaces, lowercases, removes blanks and duplicates, and sorts in one spill, replacing an hour of manual cleanup.

Checklist:
- #REF!: clear C3:C100 and do not type there; the result must spill down.
- Missing rows: widen A2:A100 if your list is longer; keep the header out.
- Numbers sort as text (10 before 2): use for emails/names, not amounts.
- Blank result: every input cell is empty or spaces only.
- Formula error in some locales: replace commas with semicolons."""


def validate(text):
    """Enforce the bounty gate and required section markers."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    for ch in text:
        if ord(ch) < 32 and ch != "\n":
            raise ValueError(f"control character not allowed: {ch!r}")
    for marker in ("Paste in C2:", "=IFERROR(LET(", "Example - A2:A6",
                   "Result in C2:C4:", "When to use:", "Checklist:"):
        if marker not in text:
            raise ValueError(f"missing required section marker: {marker}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
