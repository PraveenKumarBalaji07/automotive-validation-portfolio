# Automotive Validation Portfolio

Python and CAPL test automation for automotive ECUs — CAN, diagnostics, SIL testing and CI — built in public, one project at a time.

> **Status:** started October 2026. Every project below is marked honestly as *Done*, *In progress* or *Planned*.

## About me

Automotive software V&V engineer with 8.5 years across the V-cycle: airbag ECU software at Robert Bosch (RBEI), infotainment ECU validation at Continental / Elektrobit in Berlin, and system test lead for an ADAS data-collection platform in Bengaluru. Five years on-site in Germany working with OEM teams.

This repo is where I turn that domain experience into hands-on, reproducible test automation.

## Projects

| # | Project | What it shows | Status |
|---|---------|---------------|--------|
| 01 | [Python basics](01-python-basics/) | Text and `.asc` log parsing, `CanFrame` validation, CLI with logging | In progress · Nov 2026 |
| 02 | [CAN log analyzer](02-can-log-analyzer/) | Decode `.asc`/`.blf` with a DBC; cycle-time, timeout and range checks; HTML report; CI | Planned · Nov 2026 |
| 03 | [CAPL examples](03-capl/) | Cyclic senders, timers, signal access, CAPL test modules | Planned · Nov 2026 |
| 04 | [UDS diagnostics](04-uds-diagnostics/) | Simulated ECU with a UDS server over ISO-TP; positive and NRC tests | Planned · Dec 2026 |
| 05 | [SIL test framework](05-sil-test-framework/) | Layered framework, fault injection, E2E checks, Docker, CI, SDV gateway | Planned · Jan–Feb 2027 |
| 06 | [AI test case generator](06-ai-test-generator/) | Requirements + DBC → reviewed pytest cases, with accuracy scoring | Planned · Mar 2027 |

## Repository layout

```
automotive-validation-portfolio/
├── 01-python-basics/        # Python refresh: parsing, CLI, pytest
├── 02-can-log-analyzer/     # Project 1: signal validation from CAN logs
├── 03-capl/                 # CAPL nodes and test modules
├── 04-uds-diagnostics/      # UDS server/client on a virtual CAN bus
├── 05-sil-test-framework/   # Project 2: SIL framework with fault injection
├── 06-ai-test-generator/    # Project 3: AI-assisted test design
├── docs/
│   └── learning-log.md      # Weekly log: built / can't explain yet / next
├── requirements.txt
└── SETUP.md                 # How to set up the environment
```

## Tech stack

Python 3.12 · python-can · cantools · pytest · Git/GitHub · *(coming: CAPL, udsoncan, Robot Framework, Docker, GitHub Actions, Jenkins)*

All CAN work runs on python-can's `virtual` bus (or `vcan0` on Linux), so anyone can run it without hardware.

## Getting started

See [SETUP.md](SETUP.md).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Notes

All DBC files, logs and requirements in this repo are written by me for practice. No employer or customer code, data or documents are used.

## Contact

[LinkedIn](https://www.linkedin.com/in/praveenkumarbalaji)
