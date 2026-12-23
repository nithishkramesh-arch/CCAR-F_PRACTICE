# Day 9 (Fri Jan 1): Questions

Answer in your own words in `notes/`, then check: [Day 9 answers](day09-answers.md). Don't open the answers until you've written yours.

## Lesson 11 questions

*Lesson 11: Writing tool descriptions Claude can't misread*

### Check yourself

In `notes/lesson11.md`, in your own words:

1. Name the five things a strong tool description contains.
2. When would you rename a tool, and when would you split it?
3. How can a line in the system prompt undo a good tool description?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A research agent has two tools, `analyze_content` and `analyze_document`, with almost the same description. Claude uses them interchangeably, and web pages often go to the document tool. What's the best fix?

- **A.** Add 8 few-shot examples to the system prompt showing which tool to pick.
- **B.** Merge both tools into one `analyze` tool.
- **C.** Rename `analyze_content` to `extract_web_results` and rewrite its description to cover web results only.
- **D.** Add a router in code that inspects each URL before every turn.

**Q2.** Tool descriptions are detailed and distinct, yet Claude still calls `analyze_content` for every request containing the word "analysis". What should you check next?

- **A.** The system prompt, for a keyword-sensitive line like "for any analysis, use analyze_content".
- **B.** Whether the model is large enough to read long descriptions.
- **C.** Whether the tool's input schema has too many fields.
- **D.** Whether the tool's name is in capital letters.

**Q3.** A single `analyze_document` tool is used for extracting figures, summarising and fact-checking. Results are inconsistent, and it's unclear what it returns in each case. What's the best redesign?

- **A.** Make its description longer, listing all three jobs.
- **B.** Split it into `extract_data_points`, `summarize_content` and `verify_claim_against_source`, each with a defined input and output.
- **C.** Add a `mode` parameter and let Claude guess the right mode.
- **D.** Replace it with a general `run_python` tool.
