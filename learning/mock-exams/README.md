# Mock exams

**Don't open these until their dates.** A mock you've already read can't tell you whether you're ready.

| Mock | Date | Scenarios | Questions | Time |
| --- | --- | --- | --- | --- |
| [Mock exam 1](mock-1-questions.md) | Tue Feb 2 | Customer support, Claude Code code generation, multi-agent research, data extraction | 60 | 120 min |
| [Mock exam 2](mock-2-questions.md) | Fri Feb 5 | Customer support (a different business), developer productivity, CI/CD, data extraction (different documents) | 60 | 120 min |

Together the two mocks cover all 6 official exam scenarios. All 120 questions are different: no question repeats between the mocks or copies one of the guide's sample questions. Each mock has 4 scenarios with 15 questions each, like the real exam, and follows the official domain weights: about 16 questions on Domain 1, 11 on Domain 2, 12 on Domain 3, 12 on Domain 4 and 9 on Domain 5.

## How these mocks were checked

Both mocks were rebuilt after an independent review (Dec 28) found that the earlier versions could be gamed by option length and letter patterns. The rebuilt versions were checked by script:

- **Letters:** each of A, B, C and D is correct exactly 15 times per mock, in a random order with no repeating pattern.
- **Length:** the correct option is the longest about a quarter of the time, and the shortest about a quarter of the time. Rules like "pick the second-longest" or "ignore the long ones" score close to chance.
- **Domains:** 16 / 11 / 12 / 12 / 9 questions, matching the guide's weights.

So if you score well, it's because you knew the answers, not because of how the options look.

## How to take a mock

1. Set a timer for **120 minutes**. That's 2 minutes per question.
2. No notes, no lessons, no searching. Exam conditions.
3. Write your answers in `notes/mock-1-answers.md`: just the question number and a letter.
4. When time is up, open the answers file and mark yourself.
5. Count your score **per domain** using the domain column in the answers file.

## What your score means

- **80% or more (48+ of 60):** ready. Keep your exam date.
- **70–79%:** close. Revise your weakest domain, then re-check.
- **Below 70%:** move the exam back 1–2 weeks (online exams can be rescheduled free up to 1 hour before).

The real exam reports a scaled score, where 720 of 1,000 is a pass. These mocks give a plain percentage, so aim for 80% to leave yourself a safety margin.

For every question you got wrong, and every one you guessed, read the explanation and note **which trap** caught you. Those patterns are what to revise before the real exam.
