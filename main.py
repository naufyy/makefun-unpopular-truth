"""One Sentence, One Unpopular Truth - entry program.

Writes the single winning sentence to /output/entry.txt.
"""
import os

ENTRY = "The quick question in Slack is never quick, and the person sending it knows that before they hit enter."
# Gate: exactly one sentence, 103 chars, within the 1-200 char limit.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
