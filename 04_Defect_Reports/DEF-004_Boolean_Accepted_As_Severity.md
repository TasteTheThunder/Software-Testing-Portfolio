# DEF-004: Boolean `true` is accepted as severity 1
Reported by: Cherukupalli Sri Ramya | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-004 |
| Module | M3 Congestion Reporting |
| Severity | S4 – Minor |
| Priority | P3 |
| Type | Input validation / type checking |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-BVA07 (`test_report_bva.py`) |

## Steps to reproduce
1. POST `/report` with `"severity": true`.

## Expected result
400 "severity must be an integer".

## Actual result
200 OK, congestion stored as 1.

## Root cause analysis
`routes.py`, line 43: in Python `bool` is a subclass of `int`, so `int(True)` returns 1 and no error is raised.

## Recommended fix
Add `if isinstance(severity, bool): return 400` before conversion.

## Evidence
The automated test is marked `xfail` with reason `DEF-004`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
