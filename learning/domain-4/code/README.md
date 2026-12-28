# Domain 4: full runnable code

Each file is the complete program behind one lesson's "Tiny code" section. Lines marked `# NEW IN THIS LESSON` are what the lesson teaches. The top of every file says how to run it and what output to expect. Sample invoices and the code under review live in [sample_data.py](sample_data.py), so each lesson file stays short.

| Lesson | File |
|---|---|
| 22 | [lesson22_explicit_criteria.py](lesson22_explicit_criteria.py) |
| 23 | [lesson23_few_shot.py](lesson23_few_shot.py) |
| 24 | [lesson24_structured_output.py](lesson24_structured_output.py) |
| 25 | [lesson25_validate_retry.py](lesson25_validate_retry.py) (also needs `pydantic`) |
| 26 | [lesson26_batches.py](lesson26_batches.py) (`submit`, then `collect` a few minutes later) |
| 27 | [lesson27_independent_review.py](lesson27_independent_review.py) |

```bash
pip install anthropic pydantic
cd learning/domain-4/code
python lesson24_structured_output.py
```

Run them from inside this folder, because they import `sample_data.py`.
