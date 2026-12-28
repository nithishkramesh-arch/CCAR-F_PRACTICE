# Domain 5: full runnable code

Each file is the complete program behind one lesson's "Tiny code" section. Lines marked `# NEW IN THIS LESSON` are what the lesson teaches. The top of every file says how to run it and what output to expect.

| Lesson | File | API calls? |
|---|---|---|
| 28 | [lesson28_case_facts.py](lesson28_case_facts.py) | yes |
| 29 | [lesson29_escalation_criteria.py](lesson29_escalation_criteria.py) | yes |
| 30 | [lesson30_error_propagation.py](lesson30_error_propagation.py) | yes (one, for the report) |
| 31 | [lesson31_context/](lesson31_context/) | only with `--run` |
| 32 | [lesson32_confidence.py](lesson32_confidence.py) | no |
| 33 | [lesson33_provenance.py](lesson33_provenance.py) | yes (one, for the synthesis) |

```bash
pip install anthropic
cd learning/domain-5/code
python lesson32_confidence.py
```
