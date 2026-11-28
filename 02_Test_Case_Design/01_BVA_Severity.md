# Boundary Value Analysis – Congestion Severity
Prepared by: Cherukupalli Sri Ramya | Module: M3 Congestion Reporting (`POST /report`) | Script: `test_report_bva.py`

**Input domain:** severity is an integer, 0 ≤ severity ≤ 20. Road used: Koramangala – Indiranagar (base weight 6).

| TC ID | Boundary | Input severity | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC-BVA01a | Min | 0 | 200, congestion = 0 | 200, congestion = 0 | Pass |
| TC-BVA01b | Min+ | 1 | 200, congestion = 1 | 200, congestion = 1 | Pass |
| TC-BVA01c | Nominal | 10 | 200, congestion = 10 | 200, congestion = 10 | Pass |
| TC-BVA01d | Max− | 19 | 200, congestion = 19 | 200, congestion = 19 | Pass |
| TC-BVA01e | Max | 20 | 200, congestion = 20 | 200, congestion = 20 | Pass |
| TC-BVA02a | Min− (robust) | −1 | 400 "between 0 and 20" | 400 | Pass |
| TC-BVA02b | Max+ (robust) | 21 | 400 "between 0 and 20" | 400 | Pass |
| TC-BVA03 | Wrong type | "abc" | 400 | 400 | Pass |
| TC-BVA04 | Rejected input | 21 | Road congestion unchanged (0) | 0 | Pass |
| TC-BVA05 | Max+ fraction | 20.5 | 400 (above maximum) | 200, stored as 20 | **Fail – DEF-002** |
| TC-BVA06 | Fraction in range | 19.9 | 400 (not an integer) | 200, stored as 19 | **Fail – DEF-003** |
| TC-BVA07 | Wrong type | true | 400 (not an integer) | 200, stored as 1 | **Fail – DEF-004** |

**Number of test cases:** 4n + 1 = 5 normal boundary values for one variable, plus 2 robust values and 5 robustness/type checks = 12.
