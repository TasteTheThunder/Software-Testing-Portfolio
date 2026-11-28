# Test Execution Summary Report
Prepared by: Cherukupalli Sri Ramya | Build: `v1.0-under-test`

## Overview
| Metric | Value |
|---|---|
| Total test cases designed and automated | 72 |
| API / black-box / white-box tests | 60 (52 passed, 8 failed as expected = defects) |
| Selenium UI tests | 12 ([FILL] passed) |
| Defects found | 8 (2 Major, 1 Moderate, 5 Minor) |
| Requirements covered | 11 / 11 (100%) |
| Basis path coverage of `report_congestion()` | 5 / 5 (100%) |
| Mutation score | 80% (8 of 10 mutants killed) |

## Techniques applied
Boundary Value Analysis (severity, ratio thresholds, severity labels), Equivalence Class Partitioning (route inputs), Cause-Effect Decision Table (report rules), State Transition (road traffic level), Basis Path Testing with Cyclomatic Complexity, API integration testing, Selenium UI automation and Mutation Testing.

## Key findings
1. The congestion logic does not match its own specification: reports overwrite instead of accumulating (DEF-001), and congestion is saved to disk although the README says it resets (DEF-005).
2. Severity validation converts before checking, so fractions and booleans slip through the 0–20 rule (DEF-002, DEF-003, DEF-004).
3. Some validation exists only in the frontend (DEF-007), and two error messages point users to the wrong problem (DEF-006, DEF-008).
4. Routing itself is correct: all hand-calculated Dijkstra paths matched, and routes recalculate correctly after congestion.

## Recommendation
Fix DEF-001 and DEF-005 before any further release, then tighten input validation in `routes.py`. The `xfail` tests act as regression tests: once a defect is fixed, its test will pass and must have its `xfail` marker removed.
