# Equivalence Class Partitioning – Route Computation
Prepared by: Aadya Banninthaya | Module: M2 Route (`GET /route`) | Script: `test_route_api.py`

## Equivalence classes
| Input | Valid classes | Invalid classes |
|---|---|---|
| source | V1: one of the 10 known locations (exact case) | I1: missing, I2: empty string, I3: unknown name (e.g. Hebbal), I4: known name in wrong case |
| destination | V2: one of the 10 known locations, different from source | I5: missing, I6: same as source |

## Test cases (weak normal + weak robust)
| TC ID | Classes covered | Input | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-R01 | V1, V2 | 5 valid pairs (see Dijkstra file) | 200, correct path and cost | As expected | Pass |
| TC-R02 | V1, V2 | Whitefield ↔ Jayanagar both ways | Same cost, reversed path | As expected | Pass |
| TC-R03 | V1, V2 | Electronic City → MG Road | edges = path length − 1 | As expected | Pass |
| TC-R04 | V1, V2 | HSR Layout → Indiranagar after congestion | Route changes | As expected | Pass |
| TC-R05 | I1 | no source | 400 | 400 | Pass |
| TC-R06 | I5 | no destination | 400 | 400 | Pass |
| TC-R07 | I2 | source = "" | 400 | 400 | Pass |
| TC-R08 | I3 | source = Hebbal | Rejected (400/404) | 404 | Pass |
| TC-R09 | I4 | source = koramangala | 400 with "invalid location" message | 404 "no route found" | **Fail – DEF-006** |
| TC-R10 | I6 | Jayanagar → Jayanagar | 400 | 200, cost 0 | **Fail – DEF-007** |
