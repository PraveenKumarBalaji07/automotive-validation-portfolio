# 05 · SIL test framework

**Status:** Planned · Jan–Feb 2027

A software-in-the-loop test setup for a central-locking ECU, with a layered test framework.

## Planned architecture

Tests → keywords/steps → bus adapter interface → drivers (virtual CAN now, real hardware later)

## Planned features

- 12 requirement-based tests with traceability markers
- Fault injection: dropped, delayed and corrupted frames; E2E counter and CRC errors
- Per-test trace capture, analyzed by project 02 on failure
- Docker image and CI on every push; nightly regression in Jenkins
- SDV layer: CAN-to-MQTT gateway and OTA update/rollback tests
