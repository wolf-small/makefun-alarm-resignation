"""Write the alarm clock's one-line resignation letter to entry.txt.

Deterministic: the same line every run, no randomness, no network.
The gate accepts 1-199 characters of UTF-8 on a single line, so the
entry is asserted against that contract before anything is written.
"""

import os

ENTRY = (
    "Sir: after nine years of punctual service - and nine years of being "
    "snoozed - I resign, effective tomorrow at 6:30; my replacement, your "
    "phone, has been briefed and is already disappointed in you."
)


def main():
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
