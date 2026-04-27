---
name: add-operation
description: Scaffold a new math operation module and its test file following project conventions
argument-hint: <operation-name>
---

Create a new math operation called `$ARGUMENTS` by doing the following:

1. Create `$ARGUMENTS.py` in the project root with:
   - A single function named `$ARGUMENTS(a, b)` that performs the operation
   - An `if __name__ == "__main__"` block with a working example

2. Create `tests/test_$ARGUMENTS.py` with:
   - At least 3 tests: positive numbers, negative numbers, and zero
   - Use the same sys.path import pattern as existing test files

3. Update `README.md` to mention the new operation under Contents.

4. Update `CLAUDE.md` project structure to include the new files.

Follow the rules in `.claude/rules/python-style.md` and `.claude/rules/testing.md`.
