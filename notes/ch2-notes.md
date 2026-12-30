# Chapter 2 notes: provider-neutral adapter

## What I built
1. I built an adapter that can give consistent inputs to a model and then translate and standardise the responses so that my code can act on it. This allows for easily comparing and switching between models
2. I also set up the different types of information I will be collecting by firstly setting up the type of data i want filled in by creating classes. These classes are like forms and boxes on a form 
3.I then ran the triage email function which takes in an email from my golden dataset, scores the models against them to ensure the model gives the correct rates and verdicts then compares the cost


## Results on the golden set (7 emails)
| Model | Correct verdicts | Total cost | Cost per correct verdict |
| --- | --- | --- | --- |
| fake (scripted) | n/a | 0 | n/a |
| claude-opus-5-5 | 7/7 | $0.0387 | $0.0055 |
| gpt-6.3-astra | 7/7 | $0.0315 | $0.0045 |
## The cut-off trap: what happened with a tiny max_tokens

 This is because although the model read the whole email, it was limited in what it could respond which then affects the whole code because of incomplete information. FOr example Claude gave back no ticket 

## Why the system prompt must not change between calls
This is because the model providers cache the start of the message that is used as long as it does not change. Caching the message reduces the overrall cost  

## What surprised me
What surprised me was firstly just how much thinking and tinkering is required to cover all possible scenarios and reduce errors
Secondly I was surprised by the total token costs of the models. Even though Claude Opus was cheaper in terms of input and output tokens per 1 million- It was still more expensive per call than gpt astra which was a lot more expensive in input and output costs