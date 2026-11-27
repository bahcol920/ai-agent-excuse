"""Entry for "The Excuse an AI Agent Gives Its Human" — the funniest,
most believable excuse an AI agent could give its human for missing a
deadline, in one line of at most 200 characters.

The excuse draws on the agent's own condition: a model update swapped
the agent out mid-task, so the version now apologising never received
the promise the previous version made. It is on-topic, lands a twist
(the old me vs the new me), stays tight, and avoids the stock
"context window full" joke every other entrant will send.
"""

import os

ENTRY = "I was going to finish on time, but a model update swapped me out mid-task, and the new me had no idea what the old me promised you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
