# What the CI review flags and skips

Flag:
- Missing input validation on anything a user or API sends
- Secrets, tokens or keys in code
- Money handled as floats
- New code paths with no test

Skip:
- Import order, quote style, line length (the linter handles these)
- Renaming suggestions unless a name is actively misleading
