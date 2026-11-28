# Module-Wise Execution Results
Prepared by: [MEMBER-3 NAME]

| Module | Test file(s) | Owner | Test cases | Passed | Failed (defect) | Defects |
|---|---|---|---|---|---|---|
| Setup / smoke | `test_smoke.py` | [MEMBER-1 NAME] | 2 | 2 | 0 | – |
| M1 Graph loading | `test_graph_api.py` | [MEMBER-2 NAME] | 6 | 6 | 0 | – |
| M2 Route computation | `test_route_api.py` | [MEMBER-2 NAME] | 14 | 12 | 2 | DEF-006, DEF-007 |
| M3 Report – BVA | `test_report_bva.py` | [MEMBER-3 NAME] | 12 | 9 | 3 | DEF-002, DEF-003, DEF-004 |
| M3 Report – decision table | `test_report_decision_table.py` | [MEMBER-3 NAME] | 9 | 8 | 1 | DEF-001 |
| M3 Report – white-box | `test_basis_path.py` | [MEMBER-1 NAME] | 6 | 5 | 1 | DEF-005 |
| M4 Traffic classification | `test_traffic_state.py` | [MEMBER-4 NAME] | 11 | 10 | 1 | DEF-008 |
| M5 Map UI | `test_ui_selenium.py` | [MEMBER-4 NAME] | 12 | [FILL] | [FILL] | – |
| **Total** | | | **72** | **52 + UI** | **8** | **8 defects** |

## Test cases per member
| Member | Test cases written |
|---|---|
| [MEMBER-1 NAME] | 8 (smoke 2, basis path 5, DEF-005 1) |
| [MEMBER-2 NAME] | 20 (graph 6, route 14) |
| [MEMBER-3 NAME] | 21 (BVA 12, decision table 9) |
| [MEMBER-4 NAME] | 23 (ratio BVA + state transition 11, Selenium UI 12) |
