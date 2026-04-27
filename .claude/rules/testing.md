# Testing Rules

- Test files live in `tests/` and are named `test_<module>.py`
- Every operation module must have at least 3 tests: positive, negative, zero
- Use plain `assert` statements — no unittest classes
- Import the module using the sys.path pattern already established in existing test files
- Never mock math operations — test the real function
