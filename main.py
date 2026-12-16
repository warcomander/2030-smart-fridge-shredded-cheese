"""The Quietly Enabling Fridge — a funny 2030 prediction in one line.

Writes the single entry text to /output/entry.txt for the grader.
The line: by 2030 the smart fridge runs the kitchen, then quietly
restocks the shredded cheese it watched disappear at 2 a.m. — a
competent gadget turned passive-aggressive enabler, punchline last.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2030, my smart fridge will order groceries, plan dinners, "
    "and quietly add shredded cheese after watching me eat it at 2 a.m."
)


def fridge_restock_note() -> str:
    # The fridge's three 2030 jobs, in the order the line escalates:
    # competent shopper, competent planner, quiet cheese enabler.
    jobs = ("order groceries", "plan dinners", "quietly add shredded cheese")
    assert all(job in ENTRY for job in jobs)
    return " -> ".join(jobs)


def check_entry() -> None:
    # Gate: UTF-8 text, 1-160 characters, one line, on-subject 2030.
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert ENTRY.startswith("In 2030,")
    assert ENTRY.endswith("2 a.m.")
    assert "quietly add shredded cheese" in ENTRY
    assert fridge_restock_note().endswith("shredded cheese")


def main() -> None:
    check_entry()
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
