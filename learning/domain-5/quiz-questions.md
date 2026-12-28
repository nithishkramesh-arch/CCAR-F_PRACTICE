# Domain 5 quiz: questions

Day 30 (Mon Feb 1). Eight exam-style questions across Lessons 28–33. Target: 7 of 8. Write your answer and why each other option is wrong, then check [the answers](quiz-answers.md).

**Q1.** A support agent summarises older turns. Later it tells the customer "your refund is being processed" but can't say the amount or date it promised earlier. What's the best fix?

- **A.** Stop summarising and keep the full history, moving to a larger context window.
- **B.** Re-ask the customer to confirm the amount and date before every promise.
- **C.** Tell the summariser to keep all amounts, dates and promises exactly as stated.
- **D.** Keep exact amounts, dates and promises in a case-facts block outside the summary, sent every turn.

**Q2.** A frustrated customer writes: "This is ridiculous, my screen arrived cracked, here's the photo." Damage replacements with photos are standard policy. What should the agent do?

- **A.** Acknowledge the frustration and process the replacement, escalating only if the customer asks for a human.
- **B.** Escalate immediately because the customer is upset.
- **C.** Ask a second model whether the case is safe to resolve before acting.
- **D.** Escalate because sentiment is negative.

**Q3.** A customer asks the agent to match a competitor's lower price. Your policy covers price adjustments on your own site only and says nothing about competitors. What should happen?

- **A.** Refuse, because the policy only lists own-site adjustments.
- **B.** Escalate, because the policy is silent on this request.
- **C.** Match the price, since a small refund costs less than an escalation.
- **D.** Offer a smaller discount as a compromise the agent can approve.

**Q4.** The document-analysis helper can't open 3 of 10 papers, and returns only the 7 it analysed, marked as complete. What's the problem, and what's the better behaviour?

- **A.** No problem, as long as the final report is based only on the 7 analysed papers.
- **B.** It should retry the 3 papers with backoff, then return "3 unavailable".
- **C.** It hides the failure; it should report which 3 failed, why, what it tried, and its partial results, so coverage gaps can be marked.
- **D.** It should quietly replace the 3 papers with similar ones it can open.

**Q5.** Three hours into exploring a codebase, Claude Code's answers about earlier-found classes become vague and inconsistent. Which combination helps most?

- **A.** Scratchpad notes of key findings, plus `/compact` to condense old discovery output.
- **B.** `/compact` alone, relying on its summary to keep the earlier findings.
- **C.** A fresh session that rediscovers the classes quickly.
- **D.** Repeating the earlier findings in each message.

**Q6.** Your extractor is 96% accurate overall. Spot checks show handwritten receipts are often wrong. What should guide your review strategy?

- **A.** The overall 96%, re-measured monthly.
- **B.** Accuracy measured by document type and field, plus stratified sampling within each type.
- **C.** A random 5% sample of all documents.
- **D.** The model's raw self-reported confidence, without calibration.

**Q7.** Two credible reports give different adoption rates: 18% (2023 survey) and 31% (2026 survey). How should the synthesis present them?

- **A.** Use 31%, the newer figure, and drop the older one.
- **B.** Average them to 24.5%.
- **C.** Use the larger sample's figure only.
- **D.** Show both with sources and dates, noting the difference may be growth over time.

**Q8.** A synthesiser receives long, reasoning-heavy reports from 5 helpers and runs short of context. What's the best change upstream?

- **A.** Make helpers return structured key facts, citations and relevance scores instead of full reasoning.
- **B.** Have the synthesiser summarise each report before it reads the next one.
- **C.** Give the synthesiser a model with a larger context window.
- **D.** Ask helpers to keep their reports under 500 words.
