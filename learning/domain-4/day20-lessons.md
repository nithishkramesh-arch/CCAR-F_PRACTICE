# Day 20 (Mon Jan 18): Lessons

Questions for today: [Day 20 questions](day20-questions.md)

**Contents**

- [Lesson 22: Explicit criteria, fewer false alarms](#lesson-22-explicit-criteria-fewer-false-alarms)

## Lesson 22: Explicit criteria, fewer false alarms

*Exam task 4.1 · Domain 4 (20% of the exam)*

### 1. The idea

To make Claude report only what matters, give it **specific categories** of what to report and what to skip, with examples, instead of vague advice like "be conservative" or "only report high-confidence issues".

### 2. The analogy

A smoke alarm that goes off every time you make toast. After a week, the family takes the battery out, and now it won't warn them about a real fire either. **False alarms destroy trust in the true alarms.** The fix isn't "be less sensitive" in general. It's teaching the alarm the difference between toast and fire.

### 3. The picture

| Vague instruction (doesn't work) | Explicit criteria (works) |
| --- | --- |
| "Check that comments are accurate" | "Flag a comment only when it claims behaviour that contradicts what the code actually does" |
| "Be conservative" | "Report: bugs, security issues, data loss. Skip: style, naming, local patterns the team uses" |
| "Only report high-confidence findings" | "High = can crash or corrupt data, e.g. unchecked `None`. Medium = wrong result in an edge case. Low = misleading but harmless" |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **False positive** | A reported problem that isn't really a problem |
| **Precision** | Of everything reported, the share that's real |
| **Explicit criteria** | Concrete rules for what counts, and what doesn't |
| **Categorical criteria** | Criteria by type of issue (security, bug, style), not by a feeling of confidence |
| **Severity level** | How serious a finding is, defined with examples |

### 5. Tiny code

A review prompt with explicit criteria and severity defined by code examples:

```python
REVIEW_PROMPT = """Review the code below.

REPORT only these categories:
- Bugs: wrong results, crashes, unhandled None or empty input
- Security: secrets in code, injection, unvalidated user input
- Data loss: writes that can overwrite or delete data unexpectedly
- Misleading docs: a comment or docstring that claims behaviour the code doesn't have

DO NOT REPORT:
- Style, formatting, naming style (camelCase vs snake_case, short names)
- Our accepted patterns: bare `print` for debug logging, single-letter loop variables
- Comments, unless a comment claims behaviour the code does not have

SEVERITY:
- high: can crash or corrupt data. Example: `total = sum(x.price for x in items)` where items can be None
- medium: wrong result in an edge case. Example: `days = (end - start).days` ignoring time zones
- low: misleading but harmless. Example: a comment or docstring that describes behaviour the code no longer has

For each finding give: file, line, category, severity, issue, suggested fix.
"""
```

**When one category keeps producing false alarms:** say "comment accuracy" findings are mostly wrong and developers have started ignoring **all** findings. **Temporarily turn that category off** to restore trust in the others, then improve its criteria and examples before turning it back on.

**Full runnable file:** [lesson22_explicit_criteria.py](code/lesson22_explicit_criteria.py) reviews the same planted-bug file with a vague prompt and with this one, so you can compare the noise.

### 6. Exam tips

- Explicit, categorical criteria improve precision. "Be conservative" and "only high-confidence" don't.
- High false-positive categories undermine trust in the accurate categories too.
- Say what to report **and** what to skip.
- Define severity levels with concrete code examples for consistent classification.
- Temporarily disable a noisy category while you fix its prompt.

### Next

Now answer the [Lesson 22 questions](day20-questions.md#lesson-22-questions).
