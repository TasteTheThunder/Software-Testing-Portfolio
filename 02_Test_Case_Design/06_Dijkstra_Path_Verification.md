# Dijkstra Expected-Path Verification
Prepared by: Aadya Banninthaya | Module: M2 | Script: `test_route_api.py` (TC-R01, TC-R04)

Expected paths were **calculated by hand** from the base weights in `graph.json`, with all congestion set to 0.

## Road network (base weights)
| Road | Base | Road | Base |
|---|---|---|---|
| Koramangala – BTM Layout | 3 | Indiranagar – Marathahalli | 5 |
| Koramangala – HSR Layout | 4 | MG Road – Jayanagar | 5 |
| Koramangala – Indiranagar | 6 | Electronic City – Silk Board | 6 |
| Koramangala – Silk Board | 5 | Silk Board – HSR Layout | 3 |
| BTM Layout – Jayanagar | 4 | Whitefield – Marathahalli | 4 |
| BTM Layout – Silk Board | 2 | Marathahalli – HSR Layout | 6 |
| Indiranagar – MG Road | 4 | | |

## Expected shortest paths
| Source → Destination | Shortest path | Cost | Next-best alternative |
|---|---|---|---|
| Whitefield → Jayanagar | Whitefield, Marathahalli, Indiranagar, MG Road, Jayanagar | 18 | via HSR, Koramangala, BTM = 21 |
| Electronic City → MG Road | Electronic City, Silk Board, BTM Layout, Jayanagar, MG Road | 17 | via Koramangala, Indiranagar = 21 |
| Koramangala → Jayanagar | Koramangala, BTM Layout, Jayanagar | 7 | via Silk Board, BTM = 11 |
| HSR Layout → Indiranagar | HSR Layout, Koramangala, Indiranagar | 10 | via Marathahalli = 11 |
| BTM Layout → Koramangala | BTM Layout, Koramangala | 3 | via Silk Board = 7 |

All five matched the API output. **Status: Pass.**

## Recalculation check (TC-R04)
Report severity 10 on Koramangala – Indiranagar (6 → 16). HSR Layout → Indiranagar via Koramangala becomes 4 + 16 = 20, so the route switches to HSR Layout → Marathahalli → Indiranagar = 11. **Status: Pass.**
