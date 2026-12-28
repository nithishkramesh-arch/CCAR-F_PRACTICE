# Day 27 (Wed Jan 27): Lessons

Questions for today: [Day 27 questions](day27-questions.md)

**Contents**

- [Lesson 29: When to escalate, and what to do when it's unclear](#lesson-29-when-to-escalate-and-what-to-do-when-its-unclear)

## Lesson 29: When to escalate, and what to do when it's unclear

*Exam task 5.2 · Domain 5*

### 1. The idea

Escalate to a human for three reasons only: the customer asks for one, the policy doesn't cover the request (a gap, or a request for an exception), or the agent can't make progress. Don't escalate because a customer sounds upset or because the agent "feels" unsure, and when a lookup finds several possible matches, ask for more details instead of guessing.

### 2. The analogy

A good bank clerk.

- A customer says "I want to speak to the manager." The clerk fetches the manager straight away, without first trying to argue them out of it.
- A customer is annoyed about a simple fee reversal the clerk can do. The clerk says "I understand, I can fix that right now", and only calls the manager if the customer still insists.
- A customer asks for something the rulebook doesn't mention at all, like matching a competitor's rate. The clerk escalates, because the rule is **silent**, even though the request isn't complicated.
- Two accounts share the name "R. Kumar". The clerk asks for the account number. They never just pick one.

### 3. The picture

| Situation | Action |
| --- | --- |
| Customer **explicitly** asks for a human | Escalate **immediately**, without investigating first |
| Customer is frustrated, but the issue is simple and within your ability | Acknowledge the frustration, **offer to resolve**; escalate if they ask again |
| Policy is **ambiguous or silent** on this request | Escalate, even if the case looks simple |
| Customer asks for an **exception** to a rule the policy covers | Escalate: exceptions are a human's decision |
| No meaningful progress is possible | Escalate, with a hand-off summary (Lesson 7) |
| A lookup returns **several** matching customers | Ask for another identifier; never pick one by guessing |
| Customer sounds angry, but the issue is straightforward | **Not** a reason to escalate on its own |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Escalation trigger** | A condition that should send the case to a human |
| **Policy gap** | A request the policy doesn't address |
| **Sentiment-based escalation** | Escalating because the customer sounds upset. Unreliable: mood doesn't measure complexity |
| **Self-reported confidence** | The model rating its own certainty. Poorly calibrated: often confident on hard cases |
| **Disambiguation** | Asking a question to choose between several possible matches |

### 5. Tiny code

Escalation criteria with few-shot examples in the system prompt:

```python
SYSTEM = """Escalate to a human ONLY when:
1. The customer explicitly asks for a human: escalate immediately, don't investigate first.
2. Policy doesn't clearly cover the request (it's silent or ambiguous), or the customer
   asks for an EXCEPTION to a rule the policy does cover (e.g. a return on day 45 of 30).
3. You cannot make meaningful progress.
Do NOT escalate just because the customer is upset, or because you feel unsure.

Example: "Your app is useless. Just replace the cracked screen I sent a photo of."
-> Resolve: a standard damage replacement with evidence is within policy.
   Acknowledge the frustration, then process it.

Example: "Get me a real person, now."
-> Escalate immediately with a hand-off summary.

Example: "Competitor X sells this cheaper. Match their price."
-> Escalate: our policy covers price drops on our own site and says nothing about
   competitors' prices.

Example: "I know it's been 45 days, but please take this back."
-> Escalate: this is a request for an exception to the 30-day rule. Don't refuse it
   yourself and don't grant it yourself.

If get_customer returns more than one match, ask for the order number or phone
number. Never choose between matches yourself.
"""
```

**Full runnable file:** [lesson29_escalation_criteria.py](code/lesson29_escalation_criteria.py) tests the criteria on five messages: upset but within policy, a request for a human, a policy gap, two matching customers, and a routine question.

### 6. Exam tips

- Valid triggers: explicit request for a human, policy exception or gap, no meaningful progress.
- Explicit demand → escalate immediately. Straightforward issue + frustration → offer to resolve first; escalate if they repeat the request.
- Sentiment and self-reported confidence are unreliable stand-ins for case complexity.
- Multiple matches → ask for more identifiers, never choose by heuristic.
- The first fix for poor escalation decisions is **explicit criteria with few-shot examples**, not classifiers, sentiment analysis or confidence thresholds (sample question 3).

### Next

Now answer the [Lesson 29 questions](day27-questions.md#lesson-29-questions).
