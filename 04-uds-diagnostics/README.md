# 04 · UDS diagnostics

**Status:** Planned · Dec 2026

A simulated ECU with a UDS (ISO 14229) server over ISO-TP (ISO 15765-2) on a virtual CAN bus, plus a pytest suite.

## Planned services

0x10 session control · 0x22 read DID (VIN F190) · 0x27 security access (seed/key) · 0x19 read DTCs · 0x14 clear DTCs · 0x3E tester present

## Planned tests

Positive responses, and negative responses (NRCs) for wrong session, invalid key and unknown DID.

## Planned stack

can-isotp · udsoncan · python-can · pytest
