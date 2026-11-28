# DEF-003: Fractional severity is silently truncated
Reported by: Cherukupalli Sri Ramya | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-003 |
| Module | M3 Congestion Reporting |
| Severity | S4 – Minor |
| Priority | P3 |
| Type | Input validation |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-BVA06 (`test_report_bva.py`) |

## Steps to reproduce
1. POST `/report` with severity `19.9`.

## Expected result
400 "severity must be an integer" (the API contract says severity is an integer), or rounding that is documented.

## Actual result
200 OK, stored as 19 with no warning. The user's input is changed without telling them.

## Root cause analysis
`routes.py`, line 43: Python `int(19.9)` drops the decimal part instead of raising an error.

## Recommended fix
Same fix as DEF-002: accept only true integers (or integer strings).

## Evidence
The automated test is marked `xfail` with reason `DEF-003`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
