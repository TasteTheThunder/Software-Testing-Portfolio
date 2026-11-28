# Requirements Traceability Matrix
Prepared by: Aadya Banninthaya. Requirements are taken from the project README (application specification).

| Req ID | Requirement | Technique | Automated tests | Defect |
|---|---|---|---|---|
| FR-01 | Show all 10 locations and 13 roads with base, congestion and current weight | Functional / API | `test_graph_api.py` (TC-G01 to G06), `test_smoke.py` | None |
| FR-02 | Compute the least-cost route between two locations using Dijkstra | Equivalence classes, expected-path verification | `test_route_api.py` (TC-R01 to R03) | None |
| FR-03 | Recalculate the route after a congestion report | Integration | `test_route_api.py` (TC-R04) | None |
| FR-04 | Reject invalid route requests (missing, empty, unknown or identical locations) | Equivalence classes | `test_route_api.py` (TC-R05 to R10) | DEF-006, DEF-007 |
| FR-05 | Report congestion with integer severity in the range 0–20 | Boundary Value Analysis | `test_report_bva.py` (TC-BVA01 to BVA07) | DEF-002, DEF-003, DEF-004 |
| FR-06 | Reported severity increases a road's congestion; severity 0 resets it | Decision table | `test_report_decision_table.py` (TC-DT01 to DT09) | DEF-001 |
| FR-07 | A report affects the road in both directions (undirected) | Decision table | `test_report_decision_table.py` (TC-DT07) | None |
| FR-08 | Classify traffic by ratio: ≤ 1.2 LOW, ≤ 2.0 MEDIUM, > 2.0 HIGH | BVA, state transition | `test_traffic_state.py` (TC-TR01, TC-ST01 to ST03) | None |
| FR-09 | Congestion resets on reload (simulation mode) | White-box / functional | `test_basis_path.py` (DEF-005 test) | DEF-005 |
| FR-10 | Clear error messages for malformed requests | Robustness | `test_basis_path.py`, `test_traffic_state.py` (TC-TR02) | DEF-008 |
| FR-11 | UI lists locations, shows route summary, severity slider 0–20 with LOW/MEDIUM/HIGH label | Selenium UI, BVA | `test_ui_selenium.py` (TC-UI01 to UI07) | None |

**Coverage:** 11 of 11 requirements traced to at least one automated test = **100%**.
