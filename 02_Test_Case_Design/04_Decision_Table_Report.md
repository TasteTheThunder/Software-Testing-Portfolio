# Cause-Effect Decision Table – Congestion Report
Prepared by: Cherukupalli Sri Ramya | Module: M3 (`POST /report`) | Script: `test_report_decision_table.py`

## Conditions and actions
| | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| C1: from and to present | F | T | T | T | T |
| C2: severity is an integer | – | F | T | T | T |
| C3: 0 ≤ severity ≤ 20 | – | – | F | T | T |
| C4: road exists between from and to | – | – | – | F | T |
| A1: 400 "from and to are required" | X | | | | |
| A2: 400 "severity must be an integer" | | X | | | |
| A3: 400 "severity must be between 0 and 20" | | | X | | |
| A4: 404 "edge not found" | | | | X | |
| A5: 200, road congestion updated | | | | | X |

## Test cases
| TC ID | Rule | Input | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-DT01 | R1 | from missing | 400, A1 | 400, A1 | Pass |
| TC-DT02 | R1 | to missing | 400 | 400 | Pass |
| TC-DT03 | R2 | severity "high" | 400, A2 | 400, A2 | Pass |
| TC-DT04 | R3 | severity 50 | 400, A3 | 400 | Pass |
| TC-DT05 | R4 | Whitefield → Jayanagar (no direct road) | 404, A4 | 404, A4 | Pass |
| TC-DT06 | R5 | Koramangala → Indiranagar, 10 | 200, congestion 10, current 16 | As expected | Pass |
| TC-DT07 | R5 | Indiranagar → Koramangala (reverse), 5 | Same road updated | As expected | Pass |
| TC-DT08 | R5 | severity 15 then 0 | Road reset to base weight | As expected | Pass |
| TC-DT09 | R5 | severity 10 twice | congestion 20 (spec: "increased by severity") | 10 | **Fail – DEF-001** |
