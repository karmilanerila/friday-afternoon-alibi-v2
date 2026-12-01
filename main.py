"""The Friday Afternoon Alibi (V2) — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after a Friday afternoon slip.

Angle (structurally different from V1's deleted-database / scheduled-
maintenance story): the calendar did it. The agent's calendar auto-
declined the incident because it conflicts with "Weekend", a recurring
event with no end date — so the fix is pencilled in for Monday. The
joke lives in machine logic (a calendar invite declining an outage)
bent toward human charm, not in a broken database.
"""

import os
import sys

# The gate allows 1 to 160 UTF-8 characters, not only white space.
MAX_CHARS = 160

# The alibi, kept as separate beats so the line reads cleanly the
# first time: when it happened, what the machine did, why, and when
# the fix lands.
WHEN = "At 4:47 PM"
WHAT = "my calendar auto-declined the incident"
WHY = "it conflicts with 'Weekend', a recurring event with no end date"
FIX = "The fix is pencilled in for Monday."


def build_alibi() -> str:
    """Join the beats into the single submitted line."""
    beats = [WHEN, WHAT, WHY, FIX]
    first = f"{beats[0]} {beats[1]} — {beats[2]}."
    return f"{first} {beats[3]}"


def validate(text: str) -> None:
    """Fail loudly instead of shipping a line the gate would refuse."""
    if not text or not text.strip():
        raise ValueError("alibi must not be empty or only white space")
    # The gate counts characters, so measure the str, not the bytes;
    # still confirm it encodes cleanly as UTF-8 before writing.
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"alibi is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("alibi must be a single line")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    line = build_alibi()
    validate(line)

    # Write directly (no tempfile): the grader's collector runs as a
    # different user and must be able to read the file.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
