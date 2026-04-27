---
name: run-tests
description: Run all tests and report results, highlighting any failures
---

1. Run the full test suite: `python -m pytest tests/ -v`
2. If all tests pass — confirm with a summary of how many passed.
3. If any tests fail — clearly list which tests failed, show the error message, and suggest a fix.
4. If pytest is not installed — tell the user to run `pip install pytest`.
