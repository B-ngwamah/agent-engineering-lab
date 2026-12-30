# Context for AI assistants in this repo

Read this before helping. It applies to Claude Code, Codex, Copilot or any other assistant.

## What this repo is

Beni's lab for learning agent engineering by building. It follows *The Little Book of Agent Engineering* (Giuseppe Paleologo, "Gappy + Agents", 23 November 2026 edition), one chapter at a time. Each chapter ends with a "Build it" task applied to one real project: a lead triage agent for tutoring-job emails from TutorCruncher. At the end the repo goes public on GitHub as a portfolio of agents Beni has built.

## How to help (important)

- **Coach, don't complete.** Beni is learning by doing. Explain, give hints, point to the right file, review code Beni wrote. Only write full solutions when Beni explicitly asks for them.
- **Explain simply.** Beni describes himself as a junior developer. Start from first principles, use everyday analogies, then add detail. Explain any symbol or jargon the first time it appears.
- **Tie everything back to the book's agent map** (below) and to the current chapter's task in `tasks/`.
- **One step at a time.** Work through the current task's steps in order. Don't jump ahead.
- British English spelling.

## The book's core idea

An agent is a brain you rent (the model) inside a body you build (the harness). The loop: build a note (context) from the history, the model proposes an action, a gate checks it, the harness runs it, the result is recorded, repeat until the model stops or the step budget runs out. An evaluator then checks whether the job really worked.

| Symbol | Meaning | Where it lives |
| --- | --- | --- |
| u | the task | input to the loop |
| pi | the model (a random policy) | an adapter in `harness/adapters.py` |
| A | the menu of tools | tool definitions |
| g | the gate (allow / ask / deny) | not built yet (Chapter 9) |
| phi | context builder (what the model sees) | not built yet (Chapter 5) |
| M | store outside the conversation | files, logs |
| T_max | step budget | `max_steps` in `harness/loop.py` |
| R | evaluator | golden set in `lead_triage_agent/data/golden.jsonl` |

Key lessons so far: the model is random, so judge it over many runs; it knows only its training and its context; it has no memory, so history is resent every call (cost grows fast, caching needs a fixed start); tool calls are tickets the model writes and the harness checks and runs; an adapter hides each provider's format.

## Current chapter

**Chapter 3: the triage agent gets its own loop.** See `tasks/ch3-build-it.md`. Earlier tasks: `tasks/ch1-build-it.md` (agent map), `tasks/ch2-build-it.md` (adapters). If Chapter 2 isn't finished, finish it first: the loop needs the adapters.

## Layout

```
harness/              Beni's own small harness (types, adapters, fake model)
lead_triage_agent/    the triage project, rebuilt on the harness
  data/golden.jsonl   7 labelled test emails (expected verdict and rate)
  fixtures/           the test emails (names and addresses replaced with placeholders)
  original_agent.py   Beni's earlier version, for reference only
tasks/                one Build it task per chapter
notes/                Beni's own notes per chapter
docs/                 plain English summaries of the book chapters
reference/            the book's companion code (miniagent); git-ignored, read-only reference
```

## Rules

- API keys come from environment variables only (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`). Never write a key into a file.
- Never read, copy or commit real client emails. Test data lives in `lead_triage_agent/fixtures/` and uses placeholders.
- The business rule (rate of 100 pounds or more = KEEP) is applied in plain code, never left to the model.
- Python 3.10 or later preferred. Files start with `from __future__ import annotations` so they also run on 3.9.
- Commit messages name the chapter, for example `ch2: provider-neutral model adapter`.
