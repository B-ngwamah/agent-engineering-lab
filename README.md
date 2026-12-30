# Agent engineering lab

I'm learning to build AI agents from first principles, one chapter at a time, and building a real one as I go.

The guide is *The Little Book of Agent Engineering* by Giuseppe Paleologo (Gappy + Agents, November 2026), a short technical course on how agents work and why they're designed the way they are. For every chapter I do two things:

1. **Explain it in plain English.** I rewrite the chapter so someone without a computer science background can follow it: the ideas first, with everyday examples, then every formula read out in words and every piece of code taken apart line by line. That's in [`docs/plain-english-companion.md`](docs/plain-english-companion.md).
2. **Build it.** I apply the chapter to one real project, a lead triage agent, so each idea ends up as working code.

The point is to show that building agents can be made simple, and that a dense technical book can be explained in language anyone can follow.

## The project: a lead triage agent

I run an admissions consulting business. Tutoring-job leads arrive by email from an agency, and I only take work at £100 an hour or more. Sorting them by hand took me about two hours a week, and a mistake meant missing a good client.

The agent reads each email, finds the hourly rate and gives a verdict:

| Verdict | When |
| --- | --- |
| KEEP | every rate in the email is £100 an hour or more |
| DISCARD | every rate is below £100 |
| UNCERTAIN | no rate found, or the rates disagree, so a person checks it |

Two design rules run through it:

- **The model extracts, plain code decides.** The model's only job is to report the rates it finds, using a tool. The £100 rule lives in ordinary Python (`decide_verdict`), so it's applied the same way every time and can be tested for free.
- **Nothing irreversible without a person.** The agent never deletes an email. Deletion will sit behind a human approval step (Chapter 9).

## Results so far

Chapter 2: the same triage code run against a hand-labelled golden set of 7 test emails, swapping only the model.

| Model | Correct verdicts | Total cost | Cost per correct verdict |
| --- | --- | --- | --- |
| claude-opus-5-5 | 7/7 | $0.0387 | $0.0055 |
| gpt-6.3-astra | 7/7 | $0.0315 | $0.0045 |

The two models tie on accuracy, so cost per correct verdict decides. GPT has the higher price per token but came out cheaper per email, because Claude used more tokens per call. Judging by the price list alone would have picked the wrong one.

## Progress

| Chapter | Topic | What I built | Status |
| --- | --- | --- | --- |
| 1 | What an agent is | Mapped the triage project onto the book's agent map ([notes](notes/ch1-agent-map.md)) | Done |
| 2 | The model as a policy | Provider-neutral adapters for Claude and OpenAI, a scripted fake model, cost per correct verdict ([notes](notes/ch2-notes.md)) | Done |
| 3 | The loop | The agent's own loop: the model decides which email to read next and when it's finished | In progress |
| 4 | Tools | Clear error messages, effect labels on every tool | Next |
| 5 | Context engineering | Trimming long emails so a full inbox fits | |
| 6 | Retrieval and memory | Remembering past verdicts; sources for every answer | |
| 7 | Verification and long tasks | Checking before finishing; escalating after repeated failures | |
| 8 | Workflows and multi-agent | Triager plus reply drafter: workflow or sub-agent? | |
| 9 | Safety and security | A permission gate; defending against instructions hidden in emails | |
| 10 | Evaluation | Running each email many times and reporting a success rate, not one lucky run | |
| 11 | Putting it together | Final design review | |

## How it's organised

```
harness/              my own small agent harness
  types.py            the shared forms: ToolCall, Reply, Tool, Model
  adapters.py         translators for Claude and OpenAI
  fake.py             a scripted model for free, offline testing
  loop.py             the agent loop (Chapter 3)
lead_triage_agent/    the project, built on the harness
  triage.py           triage one email with any model; score the golden set
  data/golden.jsonl   7 labelled test emails (expected verdict and rate)
  fixtures/           the test emails, with names and contact details replaced
tests/                tests that run with the fake model, no API key needed
tasks/                the build task for each chapter
notes/                what I built and learned in each chapter
docs/                 the plain English companion to the book
```

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...   # and/or OPENAI_API_KEY
python -m lead_triage_agent.triage
python -m unittest discover -s tests -v
```

## How I work

I write the code myself. I use AI assistants as a coach: they explain concepts, give hints and review what I've written, following the rules in [`AGENTS.md`](AGENTS.md). Each chapter is one commit, named after it.

## About the book

*The Little Book of Agent Engineering* is Giuseppe Paleologo's work, shared freely by the author ([@__paleologo](https://x.com/__paleologo) on X). The book and its companion code aren't included in this repository; get them from the author. The plain English companion here is my own study guide to it.
