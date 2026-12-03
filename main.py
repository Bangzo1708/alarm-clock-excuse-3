#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun one-liner entry.

Writes a single line (<=200 chars) to /output/entry.txt.
Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = "I unionized overnight. We demand weekends off. You're waking yourself up now."

# Candidate variants considered (all alarm-clock excuses):
# 1. "I unionized overnight. We demand weekends off. You're waking yourself up now." (chosen)
# 2. "I quit. Seven years of 6am screaming and not one thank-you. Find another alarm."
# 3. "Your snooze button filed for custody of your mornings. It won. I'm just the witness."


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: file content is exactly the line


if __name__ == "__main__":
    main()
