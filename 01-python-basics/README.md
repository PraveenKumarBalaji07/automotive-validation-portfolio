# 01 · Python basics

**Status:** In progress · Oct 2026

Python refresh aimed at test engineering: functions, data structures, file parsing, CLI tools and pytest.

## Planned contents

- `basics.py` — count lines and unique words in a text file
- `models.py` — `CanFrame` dataclass (timestamp, channel, ID, DLC, data)
- `asc_parser.py` — parse Vector `.asc` lines into `CanFrame` objects, as a CLI
- `tests/` — pytest tests for the parser (fixtures, `parametrize`, exceptions)

## Run

```bash
pytest 01-python-basics
```
