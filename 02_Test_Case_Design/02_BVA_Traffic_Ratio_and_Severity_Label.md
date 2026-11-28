# Boundary Value Analysis – Traffic Ratio and Severity Label
Prepared by: [MEMBER-4 NAME] | Module: M4 Traffic Classification, M5 UI | Scripts: `test_traffic_state.py`, `test_ui_selenium.py`

## Part A – Congestion ratio thresholds (backend data)
ratio = current_weight / base_weight. Spec: ratio ≤ 1.2 → LOW, ratio ≤ 2.0 → MEDIUM, ratio > 2.0 → HIGH.
Roads chosen so the boundary values are hit **exactly** with whole-number severities:
Koramangala – Silk Board (base 5) and Koramangala – Indiranagar (base 6).

| TC ID | Road (base) | Severity | Ratio | Boundary | Expected | Actual | Status |
|---|---|---|---|---|---|---|---|
| TC-TR01a | K – Silk Board (5) | 0 | 1.00 | Min | LOW | LOW | Pass |
| TC-TR01b | K – Silk Board (5) | 1 | 1.20 | On LOW/MEDIUM boundary | LOW | LOW | Pass |
| TC-TR01c | K – Silk Board (5) | 2 | 1.40 | Just above | MEDIUM | MEDIUM | Pass |
| TC-TR01d | K – Indiranagar (6) | 5 | 1.83 | Just below | MEDIUM | MEDIUM | Pass |
| TC-TR01e | K – Indiranagar (6) | 6 | 2.00 | On MEDIUM/HIGH boundary | MEDIUM | MEDIUM | Pass |
| TC-TR01f | K – Indiranagar (6) | 7 | 2.17 | Just above | HIGH | HIGH | Pass |
| TC-TR01g | K – Indiranagar (6) | 20 | 4.33 | Max severity | HIGH | HIGH | Pass |

## Part B – Severity label on the UI slider (frontend)
Frontend rule: value ≤ 5 → LOW, value ≤ 10 → MEDIUM, otherwise HIGH.

| TC ID | Slider value | Boundary | Expected label | Status |
|---|---|---|---|---|
| TC-UI05a | 0 | Min | LOW | Fill after run |
| TC-UI05b | 5 | LOW upper | LOW | Fill after run |
| TC-UI05c | 6 | MEDIUM lower | MEDIUM | Fill after run |
| TC-UI05d | 10 | MEDIUM upper | MEDIUM | Fill after run |
| TC-UI05e | 11 | HIGH lower | HIGH | Fill after run |
| TC-UI05f | 20 | Max | HIGH | Fill after run |
