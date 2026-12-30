# Chapters 1 and 2 in plain English (short version)

The full companion, with every formula explained, is the Claude Doc
"The Little Book of Agent Engineering: A Plain English Companion":
https://claude.ai/artifact/BswgQ9Hrom1Xb7TkiyerHb

## Chapter 1: what an agent is
- An agent is a loop: build a note from the history, the model proposes one action, a gate checks it, the harness runs it, record the result, repeat until the model says done or the step budget runs out.
- The model is the only part you don't write. Everything around it (the harness) is yours.
- Use the simplest architecture that works: program, workflow, router, agent, multi-agent.
- Agents are worth it when the path is unpredictable, results can be checked, mistakes are cheap to undo and the value covers the cost.
- Errors compound: 95% per step over 50 steps is about 8% success. Catching 90% of mistakes lifts it to about 78%. Good agents notice and fix mistakes.

## Chapter 2: the model as a policy
- The model guesses one token at a time with weighted dice, so the same input can give different outputs.
- It knows only its training and what you put in the note.
- It has no memory: every call resends the whole history, so cost grows faster than the number of steps. Keep the start of the note fixed so prompt caching can help.
- Tool calls are tickets: an id, a tool name and arguments. The model writes them; the harness checks, runs and returns the result under the same id.
- A ticket can be broken JSON, break the tool's form (schema), or be valid but wrong. Code catches the first two; only the environment and the evaluator catch the third.
- Check why the model stopped. A reply cut off at the length limit is not an answer.
- An adapter translates between the harness's types and one provider's format, so the model can be swapped. A scripted fake tests the harness, not the model.
- Judge models by cost per completed task, start with the best affordable model, record the exact model name.

## Chapter 3: the loop
- `run()` repeats: build the note, ask the model, stop if the reply was cut off or has no tool calls, otherwise execute each call and record the result. A step budget stops it regardless.
- The model picks every step; the harness decides what's possible and records what happened.
- `execute()` checks in order: known tool, valid arguments, gate, run safely, trim long output. Every failure becomes an observation the model can read, never a crash.
- A run ends answered, budget_exhausted or stopped. "Answered" only means the model stopped asking for tools; only the evaluator decides success.
- Keep the loop simple; put effort into tools, context and checking. Test the harness with a scripted model; measure the model with evaluations.
