# Agent engineering lab

Agents I'm building while working through *The Little Book of Agent Engineering*, one chapter at a time.

The main project is a **lead triage agent**: it reads tutoring-job emails, finds the hourly rate and decides whether the lead is worth following up (KEEP, DISCARD or UNCERTAIN).

| Chapter | What I built | Status |
| --- | --- | --- |
| 1 | Agent map of the triage project | to do |
| 2 | Provider-neutral model adapter (Claude, OpenAI, fake) | in progress |
| 3 | Own agent loop: the model triages the whole inbox itself | to do |

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...   # or OPENAI_API_KEY
```
