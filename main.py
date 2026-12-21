#!/usr/bin/env python3
"""Write the snooze excuse to entry.txt.

Deterministic, stdlib-only, no network, no secrets, no model calls.
The gate: /output/entry.txt is UTF-8 text of 1 to 200 characters.
The task: one funny English sentence a sleepy person says to
their alarm while asking for five more minutes of sleep. The
excuse treats the pillow as a partner in couples therapy, so the
alarm is interrupting delicate relationship work; the punchline
"finally communicating" lands last.
"""

import os

ENTRY = (
    "Five more minutes, please: my pillow and I just started "
    "couples therapy, and we're finally communicating."
)


def main() -> None:
    # Gate checks, each with a message so a failure says which rule broke.
    # "\r" is rejected too: a carriage return would break the one-line
    # rule on some readers even without a "\n". Leading/trailing space
    # is rejected so no character of the 200 budget is wasted on padding.
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    # Tabs/control chars can render as line breaks or padding in some
    # readers, and a double space wastes budget; reject both outright.
    assert all(ord(c) >= 32 and c != "\x7f" for c in ENTRY), "no control chars"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.endswith((".", "!", "?")), "entry must end as a complete sentence"
    # Empty env var counts as unset; a missing output dir is created
    # (and made readable at once), but /output itself is never chmodded.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        if out_dir != "/output":
            os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
