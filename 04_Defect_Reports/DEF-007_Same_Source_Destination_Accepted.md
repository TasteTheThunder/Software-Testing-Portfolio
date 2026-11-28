# DEF-007: Backend accepts identical source and destination
Reported by: Aadya Banninthaya | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-007 |
| Module | M2 Route Computation |
| Severity | S4 – Minor |
| Priority | P4 |
| Type | Input validation (client-side only) |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-R10 (`test_route_api.py`) |

## Steps to reproduce
1. GET `/route?source=Jayanagar&destination=Jayanagar`.

## Expected result
400, consistent with the UI, which blocks this with "Select different nodes for source and destination."

## Actual result
200 OK with path `["Jayanagar"]` and cost 0.

## Root cause analysis
The check exists only in the frontend (`main.js`, `handleRouteSubmit`). `routes.py` `get_route()` has no equivalent check, so any direct API client bypasses it.

## Recommended fix
Add `if source == destination: return 400` in `get_route()`. Validation should always be enforced on the server.

## Evidence
The automated test is marked `xfail` with reason `DEF-007`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
