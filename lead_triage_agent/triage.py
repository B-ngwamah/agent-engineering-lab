"""Chapter 2, step 4: triage one email with any model.

The model's only job is to report the rate by calling a tool.
Plain code (decide_verdict) applies the business rule.

Run from the repo root:  python -m lead_triage_agent.triage
Tip: golden.jsonl paths are relative to this folder, so build them from Path(__file__).parent.
See tasks/ch2-build-it.md, steps 4 to 6.
"""
from __future__ import annotations
from harness.types import Tool
import json
from pathlib import Path
from harness.adapters import ClaudeModel, OpenAIModel

SYSTEM_PROMPT = """You are an expert assistant that triages tutoring-job lead emails from the company TutorCruncher.
You will be given the text of one email. Each email is a potential tutoring job containing a message and an hourly rate.
Find every hourly rate in the email and report them all with the report_rates tool.Only include hourly rates. Ignore other amounts, such as a finder's fee.
If there is no hourly rate, report an empty list."""
# Note: this prompt never changes between calls (Chapter 2, step 7: caching).


def decide_verdict(rates):
    """The business rule, in plain code (from your original agent.py)."""
    if not rates:
        return "UNCERTAIN"
    if min(rates) >= 100:
        return "KEEP"
    if max(rates) <100:
       return "DISCARD"
    return "UNCERTAIN"

# TODO: the report_rate Tool
report_rates = Tool(
    name="report_rates",
    description="This tool is for determining what the rate is on an email, capture all the hourly rates as a number and if there is no rate leave the list empty",
    params={"rates":{"type": "array", "items":{"type": "number"}}},
    fn=None,
    )
# TODO: triage_email(email_text, model) -> (rate, verdict, reply)
def triage_email(email_text, model):
    messages = [{"role": "user", "content": email_text}]
    reply = model.next(SYSTEM_PROMPT, [report_rates], messages)
    if reply.stop != "tool_use":
        return [],"INCOMPLETE",reply
    rates = reply.calls[0].args["rates"]
    verdict = decide_verdict(rates)
    return rates, verdict, reply


# dollars per million tokens, checked 2026-12-30
PRICES = {
    "claude-opus-5-5": {"input": 4, "output": 20},
    "gpt-6.3-astra": {"input": 8, "output": 40},
}
def cost_of(reply, model_name):
    price = PRICES[model_name]
    input_cost = reply.input_tokens / 1_000_000 * price["input"]
    output_cost = reply.output_tokens / 1_000_000 * price["output"]
    return input_cost + output_cost

# TODO: a main block that runs the golden set and prints correct / total
if __name__ == "__main__":
    here = Path(__file__).parent
    for model in [ClaudeModel(), OpenAIModel()]:
        correct = 0
        total = 0
        total_cost = 0
        for line in (here / "data" / "golden.jsonl").read_text().splitlines():
            case = json.loads(line)
            email = (here / case["file"]).read_text()
            rates, verdict, reply = triage_email(email, model)
            total += 1
            total_cost += cost_of(reply, model.model)
            if verdict == case["expected_verdict"]:
                correct += 1
            print(case["id"], rates, verdict, "expected:", case["expected_verdict"])
        print(f"{model.model}: {correct}/{total}, total ${total_cost:.4f}")
        if correct > 0:
            print(f"cost per correct answer: ${total_cost / correct:.4f}")