# Conclusion
Prepared by: Aadya Banninthaya

This portfolio applied a full software testing life cycle to the Smart Traffic Advisory System, a Flask and Leaflet web application that recommends the least-congested route across a Bengaluru road network. Starting from an IEEE 829 test plan and a requirements traceability matrix covering all 11 requirements, the team designed test cases using Boundary Value Analysis, Equivalence Class Partitioning, Cause-Effect Decision Tables, State Transition testing and white-box Basis Path testing, and automated all 72 of them with pytest and Selenium.

Testing showed that the core routing logic is correct: every hand-calculated Dijkstra path matched the system's output and routes recalculated correctly after congestion reports. It also found 8 genuine defects. The two most important show the implementation disagreeing with its own specification: congestion reports overwrite instead of accumulating, and congestion is saved permanently although it should reset. The rest concern weak input validation and misleading error messages. Each defect is documented with steps to reproduce, root cause at the code-line level and a recommended fix, and each is captured by an automated test that will act as a regression check once it is fixed.

Mutation testing killed 8 of 10 injected faults (80%). One surviving mutant is equivalent, and the other revealed that the test data contains only whole-number road weights, which is a useful lesson in test-data design.

## Public links
* Portfolio repository: https://github.com/TasteTheThunder/Software-Testing-Portfolio
* Application repository: https://github.com/TasteTheThunder/Smart-Traffic-Advisory-System (tested version: tag `v1.0-under-test`)
* Hosted application: https://tourmaline-moxie-575501.netlify.app/
* Hosted API: https://smart-traffic-advisory-system.onrender.com/graph
