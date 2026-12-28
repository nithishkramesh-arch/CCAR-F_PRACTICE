# Lesson 18: rules that load only for matching files

## How this works (plain language)

**The analogy.** A sign that only lights up when you walk into a certain kind of room. The testing rule lights up in *any* room with test files, whichever floor it's on. A folder's `CLAUDE.md` is a sign fixed to one room's door.

**What each piece does:**
- **`.claude/rules/testing.md`:** has `paths:` globs matching test files anywhere, so it loads only when Claude touches a test file.
- **`.claude/rules/terraform.md`:** loads only for files under `terraform/`.
- **The three sample files:** one matches each rule and one matches neither, so you can watch each rule load or stay out.

**Remember for the exam:** use `paths:` rules when the files that need a convention are spread across many folders (all test files, say). Use a folder `CLAUDE.md` when the rule belongs to one folder. Narrow globs keep rules out of sessions that don't need them.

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
