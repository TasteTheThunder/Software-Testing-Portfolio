# State Transition Testing – Road Traffic Level
Prepared by: [MEMBER-4 NAME] | Module: M4 | Script: `test_traffic_state.py`

## States and events
States: **LOW** (ratio ≤ 1.2), **MEDIUM** (1.2 < ratio ≤ 2.0), **HIGH** (ratio > 2.0).
Event: `report(severity)` on a road. Road used: Koramangala – Indiranagar (base 6).

```
          report(4)              report(12)
  LOW  ───────────────▶ MEDIUM ───────────────▶ HIGH
   ▲                      ▲                      │
   │                      └──── report(3) ───────┤
   └────────────────── report(0) ────────────────┘
```

## State transition table
| Current state | Event | Next state |
|---|---|---|
| LOW | report(4) → ratio 1.67 | MEDIUM |
| MEDIUM | report(12) → ratio 3.0 | HIGH |
| HIGH | report(3) → ratio 1.5 | MEDIUM |
| HIGH | report(0) → ratio 1.0 | LOW |

## Test cases
| TC ID | Sequence | Expected states | Actual | Status |
|---|---|---|---|---|
| TC-ST01 | 0 → 4 → 12 → 0 | LOW → MEDIUM → HIGH → LOW | As expected | Pass |
| TC-ST02 | 12 → 3 | HIGH → MEDIUM | As expected | Pass |
| TC-ST03 | 12, then read `/graph` | HIGH visible in graph data | As expected | Pass |
