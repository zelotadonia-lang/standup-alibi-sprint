"""Standup Alibi Sprint.

One snoozed alarm too many, and by the time the owner wakes, the
standup has already named its blocker: the owner. The judge weighs
an unexpected twist and concrete detail above all else. The program writes
that exact line, 107 characters with no trailing newline, to
/output/entry.txt.
"""

import os

# Gate: 1-180 chars, single sentence, UTF-8, no trailing newline.
TEXT = "I snoozed my 8:55 alarm six times, woke at 9:40, and by then standup had already decided my blocker was me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
