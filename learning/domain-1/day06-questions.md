# Day 6 (Tue Dec 29): Questions

Answer in your own words in `notes/`, then check: [Day 6 answers](day06-answers.md). Don't open the answers until you've written yours.

## Lesson 9 questions

*Lesson 9: Fixed steps vs adaptive steps*

### Check yourself

In `notes/lesson9.md`, in your own words:

1. Give one task from your own work that suits a fixed chain, and one that needs adaptive steps.
    for adaptive steps, the task would be collect and seggregate the emails based on the issue or any other action points, like approval for jiras, production issues as in seperate folder, and the fixed chain would be read those collected email and draft for the day

2. Why does a 14-file review in one pass give uneven results?
    because, claude have huge inputs and the result might get diluted, so sharing all the files at a same time might distrupt the response quality from claude

3. What does the integration pass catch that per-file passes miss?
    integration test is to evaluate the overall functionality so that we can preserve the business logic and also maintains the logic with the newer code 

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A single-pass review of a 14-file pull request gives detailed comments on some files, misses obvious bugs in others, and contradicts itself across files. What should you change?

- **A.** Use a model with a larger context window.
- **B.** Require developers to split pull requests into 3–4 files.
- **C.** Run the review three times and report only issues found at least twice.
- **D.** Review each file in its own pass, then run one integration pass for cross-file issues.

    Option A is wrong, the issue here is not the larger context window, context window is nothing but input parameters count, the issue here is the attention dilution.
    Option B is wrong, the issue is might get reduce but still it will cause the attention dilution if those 3 files contains huge amount of code/changes
    Option C is wrong, it might resolve some, but it will not resolve the attention dilution and we are running the model for multiple times which cause resource wastage
    Option D is correct, it reduces the attention dilution and focuses on the single file and runs the integration to verify the functionality was correct across the application

**Q2.** You ask an agent to “improve test coverage across our 10-year-old billing system”. Which approach should it take?

- **A.** Generate tests for every file in alphabetical order, using one template.
- **B.** Put the whole codebase in one prompt and ask for all the tests at once.
- **C.** Map the codebase, find the high-risk untested areas, plan by priority, and adjust as dependencies appear.
- **D.** Ask the team to list every function needing tests before starting.

    Option A is wrong, it might distrup the functionality which might get failed in integration testing
    Option B is wrong, which will cause attention dilution problem
    Option C is correct, it should resolve the problem and then since we seggregated with priority, and we touched the high-rish untested areas which helps us to make our integration run sucessfully, since we know the flow of the funtionality
    Option D is wrong, if the application is huge, it is a manual tasks to collect those methods and we need to verify the functionality in the entire application

## Lesson 10 questions

*Lesson 10: Pausing, resuming and forking sessions*

### Check yourself

In `notes/lesson10.md`, in your own words:

1. You investigated a repo yesterday, and 30 files changed overnight. Resume or start fresh? Why?
    since it contains vast amount of changes, we need to start fresh because the old results are stale

2. Only 2 files changed. What do you tell the resumed session?
    since only 2 files are changed, we can go with resumed session to look over the changes which we have done

3. Why fork instead of trying both approaches one after another in the same session?
    that might alters the application and we cant able to keep the track of, it and each session must contain a unique goal to get the better

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** You resume yesterday’s code investigation. A teammate has since refactored 3 of 200 files, and the agent now mentions functions that no longer exist. What’s the best next step?

- **A.** Start a new session and re-explore all 200 files from scratch.
- **B.** Tell the resumed session which 3 files changed and ask it to re-analyse them.
- **C.** Fork the session and continue in the fork.
- **D.** Keep going; the agent will notice the changes on its own.

    Option A is wrong, since the changes are minimal, resuming the session by re-analyse will work
    Option B is correct
    Option C is wrong, forking the session will seperate from the base session and the changes/convos wont impact the base session, so in future, if anyone wants to access the base session, the changes which we did might get lost
    Option D is wrong, the agent doesn't noticed the changes

**Q2.** After analysing a codebase, you want to compare two refactoring approaches fairly, without the first attempt influencing the second. What should you do?

- **A.** Fork the session twice from the analysis, and try one approach in each fork.
- **B.** Try approach 1, then approach 2, in the same session.
- **C.** Start two brand-new sessions with no analysis.
- **D.** Ask the agent to imagine both approaches in one reply.

    Option A is correct, forking is the correct option
    Option B is wrong, 
    Option C is wrong, creating two seperate session is not correct for this situation
    Option D is wrong, this might cause the probabilistic issues