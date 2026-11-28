# DEF-005: Congestion is written to graph.json and does not reset on reload
Reported by: [MEMBER-1 NAME] | Classification: IEEE 1044

| Field | Value |
|---|---|
| Defect ID | DEF-005 |
| Module | M3 Congestion Reporting / data layer |
| Severity | S2 – Major |
| Priority | P1 |
| Type | Requirement mismatch / data integrity |
| Status | Open (reproduced, fix recommended) |
| Build | `v1.0-under-test` (commit `c00e188`) |
| Environment | Windows 11, Python 3.11, Flask 3.1.3 |
| Detected by | DEF-005 test (`test_basis_path.py`) |

## Steps to reproduce
1. POST `/report` with severity 15 on Koramangala – Indiranagar.
2. Create a new `GraphStore` (same as restarting the server).
3. Read the road's congestion.

## Expected result
0. The README *Persistence Note* says congestion resets on reload (simulation mode).

## Actual result
15. Every report is saved to `graph.json` on disk. The committed `graph.json` in the repository already contains leftover congestion (16 on Koramangala – BTM Layout and 15 on Koramangala – HSR Layout), so every fresh deployment starts with fake traffic.

## Root cause analysis
`graph_service.py`, line 95: `report_congestion()` calls `self._save_graph()`, which rewrites the data file on every report.

## Recommended fix
Keep congestion in memory only (remove `_save_graph()` from reports), or document persistence and reset the committed `graph.json` to zero congestion.

## Evidence
The automated test is marked `xfail` with reason `DEF-005`; it shows as **XFAIL** in the pytest output until the defect is fixed. Screenshot: `07_Screenshots/` (pytest output).
