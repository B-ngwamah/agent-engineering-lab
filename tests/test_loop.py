"""Chapter 3, steps 6 to 8: test the office with scripted models (no API key needed)."""
from __future__ import annotations

import unittest

# TODO: from harness.loop import run
# TODO: from harness.fake import ScriptedModel


class TestEndings(unittest.TestCase):
    # TODO: never stops -> budget_exhausted after exactly max_steps
    # TODO: cut-off reply -> stopped
    # TODO: normal run -> answered
    pass


class TestErrorSlips(unittest.TestCase):
    # TODO: unknown tool, missing argument, missing file -> error observations
    pass


if __name__ == "__main__":
    unittest.main()
