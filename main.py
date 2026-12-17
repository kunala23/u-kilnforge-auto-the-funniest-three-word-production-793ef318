"""Print one three-word production outage alert for the make.fun gate.

The entry is a single line: exactly three words before the parenthesis,
followed by a brief parenthetical reason, within 140 characters.
"""

import os

ALERT = "Rollback Needs Rollback (the undo button has trust issues)"
OUTPUT_PATH = "/output/entry.txt"


def validate(alert: str) -> None:
    """Fail loudly rather than ship an alert that breaks the form."""
    if "\n" in alert or "\r" in alert:
        raise ValueError("alert must be a single line")
    if not 1 <= len(alert) <= 140:
        raise ValueError(f"alert must be 1-140 characters, got {len(alert)}")
    head, separator, reason = alert.partition(" (")
    if not separator or not reason.endswith(")"):
        raise ValueError("alert must end with a parenthetical reason")
    if len(head.split()) != 3:
        raise ValueError(f"alert head must be exactly three words: {head!r}")
    if not reason[:-1].strip():
        raise ValueError("parenthetical reason must not be empty")


def main() -> None:
    validate(ALERT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ALERT)


if __name__ == "__main__":
    main()
