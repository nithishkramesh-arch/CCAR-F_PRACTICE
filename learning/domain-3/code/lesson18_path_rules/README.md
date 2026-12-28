# Lesson 18: rules that load only for matching files

```text
lesson18_path_rules/
├── .claude/rules/
│   ├── testing.md      paths: **/*.test.tsx, **/test_*.py  -> any test file, anywhere
│   └── terraform.md    paths: terraform/**/*               -> only under terraform/
├── app/refunds.py      matches neither rule
├── tests/test_refunds.py      matches testing.md
└── terraform/network/main.tf  matches terraform.md
```

A rule with `paths:` frontmatter loads only when Claude works with a file that matches. That keeps the context small, and a test convention reaches test files in every folder, which a folder-level CLAUDE.md can't do.

## Try it

```bash
cd learning/domain-3/code/lesson18_path_rules
claude
```

1. "Add a test for a non-damaged item to tests/test_refunds.py." It should follow Arrange / Act / Assert (testing.md loaded).
2. "Review terraform/network/main.tf." It should flag the missing tags (terraform.md loaded).
3. "Add a docstring to app/refunds.py." Neither rule applies, so neither is loaded.
