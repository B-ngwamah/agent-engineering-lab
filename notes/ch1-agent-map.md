# Chapter 1: agent map for the lead triage agent

## Where it sits on the spectrum
Currenly the triage agent sits on the workflow map. There is a defined process where we call the model to extract a rate and then code decides the verdict. There is no back and forth where the agent needs back and forth information to decide the next move


## The four questions
1. Unpredictable path? Path is predictable
2. Checkable outcome? Outcome currently is checkable
3. Cheap mistakes? The mistakes are considerable because a wrong verdict can lead to loss of potential income
4. Worth the cost? Worth the cost in terms of the time it saves it costs about half a cent per email

## The agent map
| Symbol | In my project |
| --- | --- |
| u (task) |The task of the AI t is to extract information from an email and the whole system's job is tell us if we should keep,discard or if it is uncertain and needs human review |
| A (tools) |The AI can ask for a tool to report the rates |
| E (environment) |The agent has access to a golden dataset of emails and inbox emails|
| s_t (state) |The agent only knows what we have given it |
| g (gate) |There are checks in place to manage the information outputs but no real gates |
| M (store) |Missing-Outside of the conversation a log is kept of the verdict and the actions w |
| phi (context builder) |The AI sees all the information we give it per call |
| T_max (budget) | missing |
| R (evaluator) |There is a code which checks if the verdicts are correct against the golden dataset but for real emails there is no evaluator yet |

## Why the rule lives in code
The rule lives in code because it allows for a deterministic outcome (you know what answer it will produce). Code can't stop the AI misreading a rate, but it guarantees the rule itself is applied the same way every time, and I can test it for free.

## Compounding error maths
For an agent to be successful it means that every succesful action it takes needs to be succesful making the probability of a completed workflow lower meaning that the margin of error increases. This can be addressed if the harness is able to provide feedback at each step so that mistakes can be picked up. Example: 0.98 multiplied by itself 20 times = about 67%
