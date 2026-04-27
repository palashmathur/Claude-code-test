# Python Math Utilities

A simple Python library of math utility functions, built to explore Claude Code capabilities.

## Project Structure

```
├── add.py
├── subtract.py
├── multiply.py
├── tests/
│   ├── test_add.py
│   ├── test_subtract.py
│   └── test_multiply.py
├── CLAUDE.md
└── .claude/
    ├── rules/
    │   ├── python-style.md
    │   └── testing.md
    └── skills/
        ├── add-operation/
        └── run-tests/
```

## Operations

### `add.py`
```python
from add import add
add(5, 3)   # returns 8
```

### `subtract.py`
```python
from subtract import subtract
subtract(10, 3)   # returns 7
```

### `multiply.py`
```python
from multiply import multiply
multiply(4, 5)   # returns 20
```

Each module can also be run directly:
```bash
python add.py
python subtract.py
python multiply.py
```

## Setup & Testing

No external dependencies required — standard Python 3.x only.

Install pytest to run tests:
```bash
pip install pytest
```

Run all tests:
```bash
python -m pytest tests/ -v
```

## Claude Code Skills

This repo includes two custom Claude Code skills:

- `/add-operation <name>` — scaffolds a new math operation module + tests
- `/run-tests` — runs the test suite and explains any failures
