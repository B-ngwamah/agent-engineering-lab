# Chapter 2 Build it: one brain, any provider

**Goal:** the triage code talks to OpenAI in some old files and Claude in others, each in its own format. Build a "plug adapter" so the triage code doesn't care which model it uses.

**Book link:** Chapter 2, sections 2.3 (tool calling as a typed contract) and 2.5 (the adapter). Reference code: `reference/core.py` (the types) and `reference/models.py` (ClaudeModel, ScriptedModel, to_wire). Read them, but type your own version.

Work through the steps in order. Tick each one off when it's done.

---

## Step 1: Write the types (`harness/types.py`)

- [x] `ToolCall` with `id`, `name`, `args`
- [x] `Reply` with `text`, `calls`, `raw`, `stop`
- [x] `Tool` with `name`, `description`, `params`, and a `schema` property
- [x] `Model` protocol with one method, `next(system, tools, messages) -> Reply`
- [x] A comment on every line saying what it's for, in your own words

**Hints**
- A `@dataclass` is a blank form with named boxes. It holds data; it doesn't do anything.
- A list default needs `field(default_factory=list)`, not `= []`. (Why? Ask, or look up "mutable default argument".)
- `Protocol` is a job advert: anything with a matching `next()` method counts as a Model.
- For Chapter 2 your `Tool` doesn't need the `fn` or `effect` boxes yet. Those come in Chapters 3 and 9.

**Check:** `python -c "from harness.types import ToolCall, Reply, Tool, Model; print('ok')"` prints `ok`.

## Step 2: Write two adapters (`harness/adapters.py`)

- [x] `ClaudeModel` with `next(system, tools, messages)` returning a `Reply`
- [x] `OpenAIModel` with the same method, using the Responses API (like your old `triage_tools.py`)
- [x] Both fill `Reply.stop` from the provider's own stop signal
- [x] Both keep the provider's original reply in `Reply.raw`

**How each provider spells the same idea**

| Your harness | Anthropic | OpenAI Responses API (your old code) |
| --- | --- | --- |
| a ticket | `tool_use` content block | `function_call` output item |
| ticket number | `block.id` | `item.call_id` |
| ticket details | `block.input` (already a dict) | `item.arguments` (a JSON string: use `json.loads`) |
| a result slip | `tool_result` block inside a `user` message | `function_call_output` item |
| tool form | `input_schema` | `parameters`, with `"type": "function"` |
| why it stopped | `resp.stop_reason` | check `response.status` and whether any `function_call` items came back |

**Hints**
- Start with Claude: copy the *shape* of `reference/models.py`, then type it yourself.
- For Chapter 2, the messages you send are only the system prompt plus one user message (the email). You don't need the full `to_wire` until Chapter 3's loop.
- Decide on your own stop words and map each provider onto them, e.g. `"end_turn"`, `"tool_use"`, `"max_tokens"`.

## Step 3: Write a fake (`harness/fake.py`)

- [x] `ScriptedModel(script)` that returns the next `Reply` from a list each time `next()` is called
- [x] Works with no internet and no API key

**Hint:** it's about 10 lines. Keep a counter of which reply to give next.

## Step 4: Rewire the triager (`lead_triage_agent/triage.py`)

- [x] `triage_email(email_text, model)` takes the model as an argument
- [x] The model reports the rate by calling a tool (a ticket), not by writing prose
- [x] Your plain-code rule (`decide_verdict`) turns the rate into KEEP / DISCARD / UNCERTAIN
- [x] Runs with the fake first, then Claude, then OpenAI

**Hints**
- Give the model one tool, e.g. `report_rate`, with boxes like `rate` (a number) and `found` (true or false). The model fills in the ticket; your code reads `reply.calls[0].args`.
- This keeps the book's lesson: the model extracts, plain code decides.
- With the fake, script a reply that calls `report_rate` with a made-up rate, and check the verdict comes out right.

## Step 5: Catch the cut-off trap

- [x] Set `max_tokens` very low (e.g. 5) and run once
- [x] Your code notices the stop reason and reports "incomplete" instead of trusting the reply

**Hint:** check `reply.stop` *before* looking at `reply.calls`.

## Step 6: Cost per correct verdict

- [x] Run the whole golden set (`data/golden.jsonl`) with each real model
- [x] Add up the cost of every call (your old `triage_tools.py` shows how to price tokens)
- [x] Report: correct verdicts, total cost, cost per correct verdict
- [x] Fill in the table in `notes/ch2-notes.md`

**Hint:** put the token counts into `Reply` too (e.g. a `usage` box), so the cost code doesn't need to know which provider was used.

## Step 7: Protect the cache

- [x] Check the system prompt has nothing that changes between calls (no dates, no email text)
- [x] Write one sentence in your notes on why that matters

---

**Done when:** the same triage run works with the fake, with Claude and with OpenAI by changing one line, and `notes/ch2-notes.md` has the accuracy and cost table.

**Commit:** `ch2: provider-neutral model adapter`
