# Master Defect Log (IEEE 1044)
Compiled by: Aditya Raj | Build under test: `v1.0-under-test`

| ID | Title | Module | Severity | Priority | Reported by | Status |
|---|---|---|---|---|---|---|
| DEF-001 | Congestion report overwrites the road's congestion instead of increasing it | M3 Congestion Reporting | S2 – Major | P1 | Cherukupalli Sri Ramya | Open |
| DEF-002 | Severity 20.5 (above the maximum) is accepted | M3 Congestion Reporting | S3 – Moderate | P2 | Cherukupalli Sri Ramya | Open |
| DEF-003 | Fractional severity is silently truncated | M3 Congestion Reporting | S4 – Minor | P3 | Cherukupalli Sri Ramya | Open |
| DEF-004 | Boolean `true` is accepted as severity 1 | M3 Congestion Reporting | S4 – Minor | P3 | Cherukupalli Sri Ramya | Open |
| DEF-005 | Congestion is written to graph.json and does not reset on reload | M3 Congestion Reporting / data layer | S2 – Major | P1 | Aditya Raj | Open |
| DEF-006 | Unknown or wrong-case location returns 404 "no route found" | M2 Route Computation | S4 – Minor | P3 | Aadya Banninthaya | Open |
| DEF-007 | Backend accepts identical source and destination | M2 Route Computation | S4 – Minor | P4 | Aadya Banninthaya | Open |
| DEF-008 | Non-JSON request body gives a misleading error message | M3 Congestion Reporting (error handling) | S4 – Minor | P4 | Anshya Kachroo | Open |

## Summary by severity
| Severity | Count | Defects |
|---|---|---|
| S1 – Critical | 0 | – |
| S2 – Major | 2 | DEF-001, DEF-005 |
| S3 – Moderate | 1 | DEF-002 |
| S4 – Minor | 5 | DEF-003, DEF-004, DEF-006, DEF-007, DEF-008 |

## Summary by root-cause category
| Category | Count | Defects |
|---|---|---|
| Requirement mismatch (code differs from README spec) | 2 | DEF-001, DEF-005 |
| Input validation / type checking | 4 | DEF-002, DEF-003, DEF-004, DEF-007 |
| Error handling / messages | 2 | DEF-006, DEF-008 |

Most defects sit in input handling in `routes.py`. Two concern conflicts between the documented behaviour and the implementation, which would affect every user of the hosted system.
