"""Chapter 3: the agent loop.

run()      = the office's routine: note -> model -> stop? -> execute tickets -> record -> repeat
execute()  = one ticket meets the world: known tool? valid? allowed? run safely, trim long output
validate() = check a ticket against the tool's form

See tasks/ch3-build-it.md, step 1.
"""
from __future__ import annotations

from dataclasses import dataclass

from .types import Reply, Tool, ToolCall


# TODO: Observation


# TODO: Result


# TODO: validate(tool, args) -> str | None


# TODO: execute(call, registry, gate, max_chars=8000) -> Observation


# TODO: run(task, model, tools, *, system, gate, view, max_steps, log) -> Result
