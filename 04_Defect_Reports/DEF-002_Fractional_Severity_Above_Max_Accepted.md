# DEF-002: Severity 20.5 (above the maximum) is accepted
Reported by: Cherukupalli Sri Ramya | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-002 |
| Module | M3 Congestion Reporting |
| Severity | S3 – Moderate |
| Priority | P2 |
| Type | Input validation / boundary |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-BVA05 (`test_report_bva.py`) |

## Steps to reproduce
1. POST `/report` with severity `20.5` on Koramangala – Indiranagar.

## Expected result
400 "severity must be between 0 and 20", because 20.5 is outside the allowed range.

## Actual result
200 OK, congestion stored as 20.

## Root cause analysis
`routes.py`, line 43: `int(severity)` truncates 20.5 to 20 **before** the range check on line 47, so the boundary check sees a valid value.

## Recommended fix
Reject non-integer numbers before converting: check `isinstance(severity, int)` (and not bool), then apply the range check.

## Evidence
The automated test is marked `xfail` with reason `DEF-002`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
