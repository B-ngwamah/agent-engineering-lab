# agent.py — the shared "brain" of the Lead Triage Agent.
# DEFINITIONS ONLY (no run-code), so any script can safely `import` from here.
# One source of truth: change a prompt or a function here, and every script that
# imports it updates automatically. No more copy-pasted logic across files.

from openai import OpenAI
from pydantic import BaseModel
from typing import Optional, Literal

client = OpenAI()


# ── The shape of a triage result (Pydantic validates the model's output) ──
class TriageResult(BaseModel):
    rate: Optional[float]
    verdict: Literal["KEEP", "DISCARD", "UNCERTAIN"]


# ── Agent 1: the Triager — reads one email, returns rate + verdict ──
SYSTEM_PROMPT = """You are an expert assistant that triages tutoring-job lead emails from the company TutorCruncher.
You will be given the text of one email. Each email is a potential tutoring job containing a message and an hourly rate.
Decide what action to take using these rules:
- KEEP if the rate is £100 per hour or more.
- DISCARD if the rate is below £100 per hour.
- UNCERTAIN if you cannot determine the rate.
If the email contains more than one hourly rate: mark it DISCARD only if every rate is below £100; but if any of the rates is £100 or above, mark it UNCERTAIN, because the conflicting rates need a human to check.
State the rate you found and your verdict."""


def triage_email(email_text):
    response = client.chat.completions.parse(
        model="gpt-5.6",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": email_text},
        ],
        response_format=TriageResult,
    )
    return response.choices[0].message.parsed


# ── Agent 2: the Replier — drafts a short reply for a good (KEEP) lead ──
REPLIER_PROMPT = """You are an admissions consultant. Draft a short, warm, professional reply to this tutoring-job email, expressing interest and asking to proceed. 3 to 4 sentences maximum."""


def draft_reply(email_text):
    response = client.responses.create(
        model="gpt-5.6",
        instructions=REPLIER_PROMPT,
        input=email_text,
    )
    return response.output_text


# ── The deterministic rule tool — applies the £100 rule in plain code ──
def decide_verdict(rate):
    if rate is None:
        return "UNCERTAIN"
    if rate >= 100:
        return "KEEP"
    return "DISCARD"
