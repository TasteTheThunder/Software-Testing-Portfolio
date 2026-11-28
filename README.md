# Software Testing Portfolio – Smart Traffic Advisory System
**Course:** 23ISE734 Software Testing, Semester 7, Department of Information Science and Engineering, Ramaiah Institute of Technology
**Guide:** Mrs. Kavya K S, Assistant Professor | **Academic year:** 2026–2027

## Objectives
1. Select a real web application and identify its modules and functionalities to be tested.
2. Prepare a test plan following the IEEE 829 standard.
3. Design test cases using equivalence partitioning, boundary value analysis, decision tables and state transition testing, plus white-box basis path testing.
4. Execute the test cases, record actual results and identify defects.
5. Document every defect with steps to reproduce, root cause and a recommended fix.
6. Automate the tests using pytest and Selenium, and measure test quality with mutation testing.
7. Prepare a test execution summary and quality metrics, and maintain the work on GitHub with meaningful commits.

## Team
| Name | USN | GitHub | Responsibility |
|---|---|---|---|
| Aditya Raj | 1MS23IS005 | @TasteTheThunder | Test plan, white-box testing, mutation testing, defect log |
| Aadya Banninthaya | 1MS23IS001 | @AADYA-YO | Graph and route modules, traceability, execution log |
| Cherukupalli Sri Ramya | 1MS23IS032 | @ramyacherukupalli | Report module: BVA and decision table, execution summary |
| Anshya Kachroo | 1MS23IS017 | @anshya03 | Traffic classification, Selenium UI, metrics, screenshots |

## Application under test
**Smart Traffic Advisory System** – a web app that models a Bengaluru road network as a weighted graph, accepts user congestion reports, and recommends the least-congested route with Dijkstra's algorithm on a Leaflet map.

* Source: https://github.com/TasteTheThunder/Smart-Traffic-Advisory-System (included here as the `app_under_test` submodule, frozen at tag `v1.0-under-test`)
* Live website: https://tourmaline-moxie-575501.netlify.app/
* Live API: https://smart-traffic-advisory-system.onrender.com/graph

## Results at a glance
| Metric | Value |
|---|---|
| Test cases automated | 72 (60 API/logic + 12 Selenium UI) |
| Defects found | 8 (2 Major, 1 Moderate, 5 Minor) |
| Requirements coverage | 11 / 11 = 100% |
| Basis path coverage | 5 / 5 = 100%, V(G) = 5 |
| Mutation score | 8 / 10 = 80% |

## Repository structure
| Folder | Contents |
|---|---|
| `01_Test_Plan/` | IEEE 829 test plan, requirements traceability matrix |
| `02_Test_Case_Design/` | BVA, equivalence classes, decision table, state transition, Dijkstra verification, basis path |
| `03_Test_Execution/` | Execution log, module-wise results, manual reproduction evidence |
| `04_Defect_Reports/` | Master defect log and DEF-001 to DEF-008 |
| `05_Test_Automation/` | pytest suite, Selenium tests, mutation testing, run scripts |
| `06_Test_Reports/` | Execution summary, quality metrics, mutation report |
| `07_Screenshots/` | Evidence screenshots |
| `app_under_test/` | The application, pinned to the tested version |
| `Conclusion.md` | Final conclusion and links |

## Run the tests
```powershell
git clone --recurse-submodules https://github.com/TasteTheThunder/Software-Testing-Portfolio.git
cd Software-Testing-Portfolio\05_Test_Automation
pip install -r requirements.txt
python -m pytest -m "not ui"
```
See `05_Test_Automation/README.md` for UI and mutation testing.
