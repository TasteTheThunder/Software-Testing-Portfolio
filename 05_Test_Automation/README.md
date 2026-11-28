# Test Automation
Maintained by: Aditya Raj

## Setup (once)
```powershell
git clone --recurse-submodules https://github.com/TasteTheThunder/Software-Testing-Portfolio.git
cd Software-Testing-Portfolio\05_Test_Automation
pip install -r requirements.txt
```
Selenium tests also need Google Chrome installed. Selenium downloads the matching driver automatically.

## Running
| Command | What it runs |
|---|---|
| `python -m pytest -m "not ui"` | All API, black-box and white-box tests (fast, offline) |
| `python -m pytest -m ui` | Selenium tests against the hosted website |
| `python -m pytest -m defect` | Only the 8 tests that reproduce logged defects |
| `python mutation_testing.py` | Mutation testing (10 mutants) |
| `.\run_all_tests.ps1` | Everything above, in order |

To watch the browser during UI tests: `$env:HEADLESS="0"; python -m pytest -m ui`

## How the tests are isolated
`conftest.py` loads the app from the `app_under_test` submodule (frozen at tag `v1.0-under-test`) and points it at a **temporary copy** of `graph.json` with all congestion reset to 0. Every test starts from the same clean road network, and the real data file is never modified.

## Reading the results
* **PASSED**: behaviour matches the specification.
* **XFAIL**: a test marked `@pytest.mark.defect` that reproduces a logged defect (DEF-001 to DEF-008). It is expected to fail until the defect is fixed.
* **XPASS(strict)** would mean a defect has been fixed; remove that test's `xfail` marker.

## Test files
| File | Technique | Owner |
|---|---|---|
| `test_smoke.py` | Smoke test | Aditya Raj |
| `test_basis_path.py` | White-box basis path | Aditya Raj |
| `test_graph_api.py` | API functional | Aadya Banninthaya |
| `test_route_api.py` | Equivalence classes, Dijkstra verification | Aadya Banninthaya |
| `test_report_bva.py` | Boundary value analysis | Cherukupalli Sri Ramya |
| `test_report_decision_table.py` | Decision table | Cherukupalli Sri Ramya |
| `test_traffic_state.py` | Ratio BVA, state transition | Anshya kachroo |
| `test_ui_selenium.py` | Selenium UI, severity-label BVA | Anshya kachroo |
