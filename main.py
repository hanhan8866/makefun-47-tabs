"""One-line reason for opening 47 browser tabs to fix one typo (make.fun)."""

import os

TAB_TALE = "I opened 47 tabs to double-check the company-wide email before sending — and still addressed it to 'Dear All Staph.'"

if not TAB_TALE.strip() or not 1 <= len(TAB_TALE) <= 200:
    raise SystemExit("tab excuse must be 1-200 non-blank characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as destination:
    destination.write(TAB_TALE)

# Read back what was written so a truncated or mangled write fails loudly.
with open("/output/entry.txt", encoding="utf-8") as destination:
    assert destination.read() == TAB_TALE
