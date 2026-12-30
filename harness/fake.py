"""Chapter 2, step 3: a stand-in model that replays a script.

Free, offline and identical every run: it tests the harness, not the model.

See tasks/ch2-build-it.md, step 3.
"""
from __future__ import annotations

from .types import Reply


class ScriptedModel:
    """Returns the next Reply from a fixed list each time next() is called."""
    # TODO
    def __init__(self, script):
        self.script = script
        self.position = 0

    def next(self, system, tools, messages):
        reply = self.script[self.position]
        self.position += 1
        return reply