# 01 · Python basics

**Status:** In progress · Oct–Nov 2026

Python refresh aimed at test engineering: functions, data structures, file parsing, CLI tools and (next) pytest.

## Contents

| File | What it does |
|------|--------------|
| `basics.py` | Counts lines, words, unique words and the top 3 words in a text file |
| `models.py` | `CanFrame` dataclass with validation (DLC, data length, standard/extended ID range), frame counts per ID and average cycle time per ID |
| `asc_parser.py` | Parses a Vector `.asc` log into validated `CanFrame` objects; CLI with `--file` / `--verbose`, logging and exit codes |
| `sample.txt`, `sample.asc` | Hand-written sample inputs (the `.asc` includes header lines, an extended ID, a Tx frame, an error frame and a broken frame) |
| `drills/` | Daily 30-minute drills (`first_unique.py`, `selftest.py`) |

## Run

```bash
python basics.py sample.txt
python models.py
python asc_parser.py --file sample.asc            # add --verbose to log non-frame lines
python asc_parser.py --file missing.asc; echo $?  # clean error, exit code 1
```

## Next

- `tests/` — pytest tests for the parser and `CanFrame` (fixtures, `parametrize`, exceptions)
