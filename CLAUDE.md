# Python Math Utilities — Claude Instructions

## Project Overview
A simple Python library of math utility functions. Each operation lives in its own module with a matching test file.

## Commands
- Run all tests: `python -m pytest tests/ -v`
- Run a single test file: `python -m pytest tests/test_add.py -v`
- Run a module directly: `python add.py`

## Project Structure
```
├── add.py            # Addition operation
├── subtract.py       # Subtraction operation
├── multiply.py       # Multiplication operation
├── tests/
│   ├── test_add.py
│   ├── test_subtract.py
│   └── test_multiply.py
└── .claude/
    ├── rules/        # Coding conventions
    └── skills/       # Reusable workflows
```

## Conventions
- Each math operation lives in its own file: `<operation>.py`
- Every module exposes a single function with the same name as the file
- Every module has a corresponding test file: `tests/test_<operation>.py`
- Tests must cover: positive numbers, negative numbers, and zero
- No third-party dependencies — standard Python only

## Rules
@.claude/rules/python-style.md
@.claude/rules/testing.md
