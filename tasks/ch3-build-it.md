# Chapter 3 Build it: give the triage agent its own loop

**Goal:** today your code decides the steps (open each email, call the model once, apply the rule). After this, the model decides: which email to open next, when to report a rate, when it's finished. That's when the project becomes a real agent.

**Book link:** Chapter 3 (the loop, execute, the three endings, testing with a scripted model). Reference: `reference/core.py` (`run`, `execute`, `validate`), `reference/demo.py`.

---

## Step 1: Write the loop (`harness/loop.py`)
- [ ] `Observation` (content, is_error) and `Result` (status, answer, messages, steps)
- [ ] `validate(tool, args)`: returns a message describing the problem, or None
- [ ] `execute(call, registry, gate)`: unknown tool, invalid arguments, gate, run with try/except, truncate long output
- [ ] `run(task, model, tools, *, system, gate, view, max_steps, log)`
- [ ] Add a `fn` box to your `Tool` in `harness/types.py`

**Hints:** every failure in `execute` returns an Observation, never raises. In `run`, check `reply.stop` before `reply.calls`.

## Step 2: Three tools (`lead_triage_agent/tools.py`)
- [ ] `list_emails()`: the fixture file names, one per line
- [ ] `read_email(name)`: one email's text
- [ ] `record_rate(name, rate, found)`: saves what the model found (e.g. into a dict) and returns "recorded"

**Hint:** keep them simple. Chapter 4 improves them (clear errors, paging, effect labels).

## Step 3: Keep the rule in code
- [ ] After the run, apply `decide_verdict` to each recorded rate. `record_rate` decides nothing.

## Step 4: Run it with the fake first
- [ ] Script: list, read case-01, record, read case-02, record, ... final message
- [ ] Every email ends with the verdict in `golden.jsonl`

## Step 5: Then a real model
- [ ] Same loop, your Claude or OpenAI adapter
- [ ] Task: "Triage every email in the inbox: record the hourly rate for each one, then say you're done."
- [ ] Compare with `golden.jsonl`; note any misses in `notes/ch3-notes.md`

**Hint:** your Chapter 2 adapters only sent one user message. The loop sends the whole history, including tool results, so the adapters now need the full translation (`to_wire` for Claude; `function_call_output` items for OpenAI).

## Step 6: Test the three endings (`tests/test_loop.py`)
- [ ] Never stops -> `budget_exhausted` after exactly `max_steps`
- [ ] Cut-off reply -> `stopped`
- [ ] Normal run -> `answered`

## Step 7: Test the error slips
- [ ] Unknown tool, missing argument, `read_email` on a missing file: each is an error Observation, the run continues

## Step 8: Exercise 3.1 for real
- [ ] Never-stopping model, `max_steps=5`: predict the number of messages, then count

---

**Done when:** the fake run triages all 7 emails correctly, a real model runs the whole inbox in one loop, and the tests show all three endings and all three error slips.

**Run tests:** `python -m unittest discover -s tests -v`

**Commit:** `ch3: own agent loop for triage`
