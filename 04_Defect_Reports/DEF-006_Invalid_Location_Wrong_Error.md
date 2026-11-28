# DEF-006: Unknown or wrong-case location returns 404 "no route found"
Reported by: Aadya Banninthaya | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-006 |
| Module | M2 Route Computation |
| Severity | S4 – Minor |
| Priority | P3 |
| Type | Error handling |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-R09 (`test_route_api.py`) |

## Steps to reproduce
1. GET `/route?source=koramangala&destination=Jayanagar` (lower-case k).

## Expected result
400 with a clear message such as "invalid location: koramangala".

## Actual result
404 "no route found". The user is told no road connects the places, when the real problem is a misspelt name. Location matching is also case-sensitive.

## Root cause analysis
`graph_service.py`, line 107: when a location is not in the node list, `shortest_path()` returns `None`, the same value it returns for unreachable nodes; `routes.py` line 27 maps every `None` to 404 "no route found".

## Recommended fix
Validate source and destination in `routes.py` first and return 400 for unknown names; optionally match names case-insensitively.

## Evidence
The automated test is marked `xfail` with reason `DEF-006`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
