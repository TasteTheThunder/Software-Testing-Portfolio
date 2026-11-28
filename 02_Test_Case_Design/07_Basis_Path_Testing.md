# White-Box Basis Path Testing – `report_congestion()`
Prepared by: [MEMBER-1 NAME] | File: `backend/app/routes.py` | Script: `test_basis_path.py`

## Code under test
```python
@api_bp.post("/report")
def report_congestion():
    payload = request.get_json(silent=True) or {}          # N1
    from_node = payload.get("from")
    to_node = payload.get("to")
    severity = payload.get("severity", 1)
    if not from_node or not to_node:                        # D1
        return jsonify({"error": "from and to are required"}), 400        # N2
    try:
        severity = int(severity)                            # D2
    except (TypeError, ValueError):
        return jsonify({"error": "severity must be an integer"}), 400     # N3
    if severity < 0 or severity > 20:                       # D3
        return jsonify({"error": "severity must be between 0 and 20"}), 400  # N4
    updated = store.report_congestion(from_node, to_node, severity)
    if updated is None:                                     # D4
        return jsonify({"error": "edge not found"}), 404    # N5
    return jsonify(updated)                                 # N6
```

## Control Flow Graph
```
 [N1 start] → (D1) ──T──▶ [N2: 400]
                │F
                ▼
              (D2) ──exception──▶ [N3: 400]
                │ok
                ▼
              (D3) ──T──▶ [N4: 400]
                │F
                ▼
              (D4) ──T──▶ [N5: 404]
                │F
                ▼
             [N6: 200]  → all return nodes go to [EXIT]
```
Nodes N = 11 (start, D1–D4, five return nodes, exit), Edges E = 14.

## Cyclomatic complexity
* Predicate method: P = 4 decisions → V(G) = P + 1 = **5**
* Edge–node method: V(G) = E − N + 2 = 14 − 11 + 2 = **5**
* Regions: 4 enclosed regions + 1 outer = **5**

(If compound conditions `or` are split into separate predicates, P = 6 and V(G) = 7; we treat each `if` as one decision node.)

## Basis paths and test cases
| Path | Route through CFG | Input | Expected | Actual | Status |
|---|---|---|---|---|---|
| P1 | D1(T) → N2 | `{"severity": 5}` | 400 | 400 | Pass |
| P2 | D1(F) → D2(exception) → N3 | severity "ten" | 400 | 400 | Pass |
| P3 | D1(F) → D2(ok) → D3(T) → N4 | severity −5 | 400 | 400 | Pass |
| P4 | … → D3(F) → D4(T) → N5 | Whitefield → Electronic City | 404 | 404 | Pass |
| P5 | … → D4(F) → N6 | BTM Layout → Silk Board, 8 | 200, current 10 | 200, 10 | Pass |

**Basis path coverage: 5 / 5 = 100%.**
