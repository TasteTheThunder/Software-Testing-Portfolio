# Mutation Testing Report
Prepared by: [MEMBER-1 NAME] | Script: `05_Test_Automation/mutation_testing.py`

## Method
Each mutant is a copy of the backend with exactly one small change (a fault). The normal test suite (excluding defect and UI tests) is run against it. If any test fails, the mutant is **killed**, which shows the tests can detect that kind of fault. A **surviving** mutant shows a gap in the tests.

## Output
```
ID   Operator                  File                            Result
---------------------------------------------------------------------------
M1   ROR - relational          app/routes.py                   KILLED
M2   ROR - relational          app/routes.py                   KILLED
M3   LOR - logical             app/routes.py                   KILLED
M4   AOR - arithmetic          app/services/graph_service.py   KILLED
M5   ROR - relational          app/services/graph_service.py   KILLED
M6   SVR - value               app/services/graph_service.py   KILLED
M7   CRP - constant            app/routes.py                   KILLED
M8   SDL - statement deletion  app/services/graph_service.py   SURVIVED
M9   CRP - constant            app/services/graph_service.py   SURVIVED
M10  SDL - condition removed   app/services/graph_service.py   KILLED
---------------------------------------------------------------------------
Mutation score = 8/10 = 80.00%
```

## Analysis of surviving mutants
* **M8 (break removed after reaching destination):** an *equivalent mutant*. The `break` is only an optimisation; without it Dijkstra still finds the same shortest path, just after exploring a few more nodes. No test can kill it because the output never changes.
* **M9 (rounding to 0 decimals):** survives because every road weight in `graph.json` is a whole number, so totals never have decimals. It shows a real test-data gap: adding a road with a fractional weight (for example 2.5) would kill it.

**Mutation score = 8 / 10 = 80%.** Excluding the equivalent mutant M8, the adjusted score is 8 / 9 = 88.9%.
