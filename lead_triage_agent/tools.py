"""Chapter 3, step 2: the triage agent's first tools.

See tasks/ch3-build-it.md, step 2.
"""
from __future__ import annotations

from pathlib import Path

INBOX = Path(__file__).parent / "fixtures"
RECORDED: dict[str, dict] = {}   # what the model reported, by email name

# TODO: list_emails()
# TODO: read_email(name)
# TODO: record_rate(name, rate, found)
