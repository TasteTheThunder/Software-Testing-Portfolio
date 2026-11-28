# DEF-001: Congestion report overwrites the road's congestion instead of increasing it
Reported by: Cherukupalli Sri Ramya | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-001 |
| Module | M3 Congestion Reporting |
| Severity | S2 – Major |
| Priority | P1 |
| Type | Logic / requirement mismatch |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-DT09 (`test_report_decision_table.py`) |

## Steps to reproduce
1. POST `/report` with `{"from": "Koramangala", "to": "Indiranagar", "severity": 10}`.
2. POST the same request again.
3. Read `congestion_value` in the response.

## Expected result
`congestion_value` = 20. The README says *"congestion_value is increased by the reported severity"*, so two reports of 10 should add up.

## Actual result
`congestion_value` = 10. The second report replaces the first, so repeated reports from many users never build up congestion.

## Root cause analysis
`graph_service.py`, line 93: `edge.congestion_value = float(severity)` assigns the value instead of adding to it.

## Recommended fix
Use `edge.congestion_value += float(severity)` for severity > 0, keep severity 0 as reset, and cap the total if needed.

## Evidence
The automated test is marked `xfail` with reason `DEF-001`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
