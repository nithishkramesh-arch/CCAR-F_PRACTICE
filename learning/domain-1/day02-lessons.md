# Day 2 (Wed Dec 23): Lessons

Questions for today: [Day 2 questions](day02-questions.md)

> Also today: Lesson 3 practice question 2 (in Day 1 questions) and the 5-question check from the chat.

**Contents**

- [Lesson 4: One coordinator, many helper agents](#lesson-4-one-coordinator-many-helper-agents)

## Lesson 4: One coordinator, many helper agents
*Exam task 1.2 · Domain 1*

### 1. The idea

In a multi-agent system, one **coordinator** agent splits the job, hands each piece to a specialist **helper** (subagent), collects their results and checks for gaps; the helpers never talk to each other.

**The coordinator's four jobs:**

1. **Split** the task into subtasks (decomposition).
2. **Route** each subtask to the right helper, with all the context it needs in the prompt.
3. **Collect** the helpers' results.
4. **Check for gaps** and send helpers back with targeted follow-ups until coverage is enough.

### 2. The analogy

A project lead and four specialists, each working in a **separate room with no phone**. The lead splits the project, writes each specialist a briefing, collects their reports, notices what’s missing, and sends someone back out if needed. A specialist only knows what’s written in their briefing. They can’t see the other rooms.

### 3. The picture

```mermaid
flowchart TB
    U["User question"] <--> C["Coordinator<br/>splits, routes, collects, checks for gaps"]
    C <--> S1["Web search<br/>finds sources"]
    C <--> S2["Document analysis<br/>reads papers"]
    C <--> S3["Synthesis<br/>combines findings"]
    C <--> S4["Report writer<br/>writes the report"]
```

No lines between helpers: each one starts with an empty memory and reports back only to the coordinator.

This shape is called **hub and spoke**: the coordinator is the hub, and every result flows back through it.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Coordinator** | The agent that plans, delegates, collects and checks. Also called the orchestrator |
| **Subagent (helper)** | A specialist agent that does one kind of work, such as web search |
| **Hub and spoke** | All traffic goes through the coordinator; helpers never message each other |
| **Isolated context** | Each helper starts with an empty memory. It doesn’t see the coordinator’s conversation |
| **Decomposition** | Splitting a big task into smaller subtasks |
| **Iterative refinement** | Check the result for gaps, send helpers back with targeted follow-ups, repeat until coverage is enough |

### 5. Tiny code

This shows **isolated context** with the plain API you already know. Each helper is a brand-new conversation, so it sees only what the coordinator passes in. Save as `exercise-4-research/lesson4.py`.

```python
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def run_helper(role: str, task: str) -> str:
    """One helper = one fresh conversation. It knows ONLY `role` and `task`."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=600,
        system=role,                                   # the helper's job description
        messages=[{"role": "user", "content": task}],  # no earlier history at all
    )
    return "".join(b.text for b in response.content if b.type == "text")

# The coordinator: split the topic so the pieces cover ALL of it, with no overlap
topic = "How AI is changing creative industries"
subtopics = ["visual art and design", "music", "writing and publishing", "film and video"]

# Delegate: each helper gets ONE distinct subtopic
findings = {}
for sub in subtopics:
    findings[sub] = run_helper(
        role="You are a researcher. Give 3 short, factual points.",
        task=f"Topic: {topic}. Cover ONLY this area: {sub}.",
    )

# Route results THROUGH the coordinator to the synthesis helper, written into its task
notes = "\n\n".join(f"## {sub}\n{text}" for sub, text in findings.items())
report = run_helper(
    role="You combine research notes into a short report. Use only the notes given.",
    task=f"Topic: {topic}\n\nNotes from other researchers:\n{notes}",
)
print(report)
```

**Two things to notice:**

- **The synthesis helper only knows the notes because the coordinator pasted them into its task.** Delete the `notes` from the task and it would have nothing to combine.
- **The coordinator chose the split.** If it had listed only visual subtopics, every helper would work perfectly and the report would still miss music, writing and film.

This is a simplified, hand-written coordinator. In Lesson 5 you’ll see the Agent SDK version, where Claude itself is the coordinator and decides the split.

**Full runnable file:** [lesson04_coordinator.py](code/lesson04_coordinator.py) shows all four coordinator jobs, including the gap check that sends helpers back.

### 6. Exam tips

**What the exam expects you to know about coordinators:**

- **Choose helpers by need.** A simple question shouldn’t run the whole pipeline. The coordinator decides which helpers a query actually needs.
- **Split by distinct areas** (subtopics or source types), so two helpers don’t research the same thing.
- **Loop until covered:** check the combined result for gaps, re-send helpers with targeted queries, and re-run synthesis.
- **Route everything through the coordinator.** That gives one place for logging and error handling.
- **The classic bug is a narrow split.** Too narrow a decomposition leaves whole areas uncovered.

### Next

Now answer the [Lesson 4 questions](day02-questions.md#lesson-4-questions).
