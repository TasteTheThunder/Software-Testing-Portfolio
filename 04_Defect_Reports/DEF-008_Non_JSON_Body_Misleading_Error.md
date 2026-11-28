# DEF-008: Non-JSON request body gives a misleading error message
Reported by: [MEMBER-4 NAME] | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-008 |
| Module | M3 Congestion Reporting (error handling) |
| Severity | S4 – Minor |
| Priority | P4 |
| Type | Error handling / usability |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | TC-TR02 (`test_traffic_state.py`) |

## Steps to reproduce
1. POST `/report` with body `severity=10` and header `Content-Type: text/plain`.

## Expected result
400 with a message saying the body must be JSON.

## Actual result
400 "from and to are required", even though the real problem is the body format. This makes API errors hard to debug.

## Root cause analysis
`routes.py`, line 34: `request.get_json(silent=True) or {}` silently turns an unparseable body into an empty dict, so the later field check reports missing fields.

## Recommended fix
Check `request.is_json`, or use `get_json(silent=True)` and return 400 "request body must be JSON" when it returns `None`.

## Evidence
The automated test is marked `xfail` with reason `DEF-008`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
