# 02 · CAN log analyzer

**Status:** Planned · Nov 2026

Automates manual CAN log review: decode Vector `.asc`/`.blf` logs against a DBC and flag violations.

## Requirements (to be written)

| ID | Requirement |
|----|-------------|
| REQ-LA-001 | Decode all frames in `.asc` and `.blf` logs using a DBC |
| REQ-LA-002 | Flag messages whose measured cycle time is outside the DBC cycle time ± tolerance |
| REQ-LA-003 | Flag signals outside their DBC min/max |
| REQ-LA-004 | Detect message timeouts (missing for more than 3× cycle time) |
| REQ-LA-005 | Produce an HTML report with plots and a violation table |

## Planned stack

python-can · cantools · pandas · matplotlib · pytest · GitHub Actions
