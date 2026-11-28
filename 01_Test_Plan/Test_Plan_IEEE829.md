# Software Test Plan (IEEE 829-2008)
**Project:** Software Testing Portfolio – Smart Traffic Advisory System
**Course:** 23ISE734 Software Testing, Semester 7 | **Guide:** Mrs. Kavya K S, Assistant Professor
**Test Plan ID:** STAS-TP-01 | **Version:** 1.0 | **Prepared by:** Aditya Raj

## 1. Introduction
This plan defines how the Smart Traffic Advisory System (STAS) is tested. STAS is a web application that models a small Bengaluru road network as a weighted, undirected graph. Users report congestion on a road, and the system recomputes the least-congested route between two locations using Dijkstra's algorithm and shows traffic levels on a Leaflet map.

## 2. Test Items
| Item | Version / Location |
|---|---|
| Backend (Flask REST API) | `app_under_test/backend` at tag `v1.0-under-test` (commit `c00e188`) |
| Frontend (HTML, CSS, JS, Leaflet) | `app_under_test/frontend`, hosted at https://tourmaline-moxie-575501.netlify.app/ |
| Hosted backend | https://smart-traffic-advisory-system.onrender.com |
| Road network data | `backend/app/data/graph.json` – 10 locations, 13 roads |

## 3. Features to be Tested
| Module | Feature | Interface |
|---|---|---|
| M1 | Graph loading | `GET /graph` |
| M2 | Route computation (Dijkstra) and recalculation | `GET /route?source=&destination=` |
| M3 | Congestion reporting, severity 0–20, severity 0 resets | `POST /report` |
| M4 | Traffic classification by ratio (LOW ≤ 1.2, MEDIUM ≤ 2.0, HIGH > 2.0) | Graph data / UI colours |
| M5 | Map UI: dropdowns, route summary, severity slider and labels | Hosted website |
| M6 | Input validation and error handling | All endpoints |

## 4. Features Not to be Tested
Leaflet map tile rendering, third-party CDN availability, the Jenkins/SonarQube/Trivy pipeline itself, Render/Netlify hosting infrastructure, and load or performance testing beyond functional checks.

## 5. Approach
| Level / Type | Technique | Tool |
|---|---|---|
| Black-box | Boundary Value Analysis (severity, ratio thresholds, severity labels) | pytest, Selenium |
| Black-box | Equivalence Class Partitioning (route inputs) | pytest |
| Black-box | Cause-Effect Decision Table (`/report` rules) | pytest |
| Black-box | State Transition (road LOW → MEDIUM → HIGH → LOW) | pytest |
| White-box | Basis Path Testing, Cyclomatic Complexity of `report_congestion()` | pytest |
| Integration / API | Flask test client against a temporary copy of the graph | pytest |
| UI / System | Browser automation on the hosted site | Selenium WebDriver |
| Test adequacy | Mutation testing (10 mutants) | `mutation_testing.py` |

Every test runs on a fresh temporary copy of `graph.json` with congestion reset to 0, so tests are independent and never modify the real data file.

## 6. Item Pass/Fail Criteria
A test case passes when the actual HTTP status code, response body and UI text match the expected result derived from the specification (project README). Any mismatch is logged as a defect.

## 7. Entry and Exit Criteria
**Entry:** application tagged and frozen at `v1.0-under-test`; test environment installed (Python 3.11, pytest, Flask, Selenium, Chrome); hosted site reachable.
**Exit:** all planned test cases executed; every failure logged as a defect with root cause; requirements traceability at 100%; mutation score ≥ 80%.

## 8. Suspension and Resumption
Testing is suspended if the hosted backend is unreachable for more than 15 minutes, or if the test fixture cannot load `graph.json`. It resumes once the environment is restored.

## 9. Test Deliverables
Test plan, traceability matrix, test case design documents, automated test scripts, execution logs, defect reports (IEEE 1044 style), execution summary, quality metrics, mutation report and screenshots, all in this repository.

## 10. Environment
Windows 11, Python 3.11, Flask 3.1.3, flask-cors 6.0.0, pytest 9.x, Selenium 4.x with Google Chrome, Git and GitHub.

## 11. Roles and Responsibilities
| Member | Responsibility |
|---|---|
| [Aditya Raj] ([1MS23IS005]) | Test plan, fixtures, white-box basis path testing, mutation testing, defect log, README |
| [Aadya Banninthaya] ([1MS23IS001]) | M1 Graph and M2 Route modules: equivalence classes, Dijkstra path verification, traceability matrix, execution log |
| [Cherukupalli Sri Ramya] ([1MS23IS032]) | M3 Report module: BVA on severity, decision table, module results, execution summary |
| [Anshya Kachroo] ([1MS23IS017]) | M4 Traffic classification and M5 UI: ratio BVA, state transition, Selenium, metrics, screenshots |

## 12. Risks and Mitigation
| Risk | Mitigation |
|---|---|
| Render free tier sleeps, causing a slow first response | Selenium waits up to 90 s for the backend |
| Tests changing the real `graph.json` | Fixture uses a temporary copy of the file |
| Live site shared by everyone | UI tests never submit a congestion report |
| Application code changing during testing | Tested version frozen at tag `v1.0-under-test` |

## 13. Approvals
| Role | Name | Signature |
|---|---|---|
| Faculty In-charge | Mrs. Kavya K S | |
| Test Lead | Aditya Raj | |
