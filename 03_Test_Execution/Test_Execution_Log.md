# Test Execution Log
Prepared by: Aadya Banninthaya | Build: `v1.0-under-test` | Command: `python -m pytest -m "not ui"` (from `05_Test_Automation`)

## Run 1 – API, black-box and white-box suite
| Item | Value |
|---|---|
| Date | [DATE OF RUN] |
| Executed by | Aditya Raj |
| Environment | Windows 11, Python 3.11.9, pytest 9.2.0, Flask 3.1.3 |
| Tests collected | 60 |
| Passed | 52 |
| Expected failures (XFAIL, = defects reproduced) | 8 |
| Unexpected failures | 0 |
| Duration | under 1 second |

### Console output
```

tests/test_basis_path.py::test_path1_missing_fields PASSED
tests/test_basis_path.py::test_path2_conversion_fails PASSED
tests/test_basis_path.py::test_path3_out_of_range PASSED
tests/test_basis_path.py::test_path4_road_not_found PASSED
tests/test_basis_path.py::test_path5_valid_update PASSED
tests/test_basis_path.py::test_def005_congestion_resets_on_reload XFAIL
tests/test_graph_api.py::test_tc_g01_graph_returns_200 PASSED
tests/test_graph_api.py::test_tc_g02_graph_contains_all_10_locations PASSED
tests/test_graph_api.py::test_tc_g03_graph_contains_13_roads PASSED
tests/test_graph_api.py::test_tc_g04_every_road_connects_known_locations PASSED
tests/test_graph_api.py::test_tc_g05_current_weight_equals_base_plus_congestion PASSED
tests/test_graph_api.py::test_tc_g06_base_weights_are_positive PASSED
tests/test_report_bva.py::test_tc_bva01_valid_severity_accepted[0] PASSED
tests/test_report_bva.py::test_tc_bva01_valid_severity_accepted[1] PASSED
tests/test_report_bva.py::test_tc_bva01_valid_severity_accepted[10] PASSED
tests/test_report_bva.py::test_tc_bva01_valid_severity_accepted[19] PASSED
tests/test_report_bva.py::test_tc_bva01_valid_severity_accepted[20] PASSED
tests/test_report_bva.py::test_tc_bva02_out_of_range_severity_rejected[-1] PASSED
tests/test_report_bva.py::test_tc_bva02_out_of_range_severity_rejected[21] PASSED
tests/test_report_bva.py::test_tc_bva03_text_severity_rejected PASSED
tests/test_report_bva.py::test_tc_bva04_rejected_report_does_not_change_road PASSED
tests/test_report_bva.py::test_tc_bva05_fraction_above_max_rejected XFAIL
tests/test_report_bva.py::test_tc_bva06_fractional_severity_rejected XFAIL
tests/test_report_bva.py::test_tc_bva07_boolean_severity_rejected XFAIL
tests/test_report_decision_table.py::test_tc_dt01_rule1_missing_from PASSED
tests/test_report_decision_table.py::test_tc_dt02_rule1_missing_to PASSED
tests/test_report_decision_table.py::test_tc_dt03_rule2_non_integer_severity PASSED
tests/test_report_decision_table.py::test_tc_dt04_rule3_out_of_range PASSED
tests/test_report_decision_table.py::test_tc_dt05_rule4_roads_not_connected PASSED
tests/test_report_decision_table.py::test_tc_dt06_rule5_valid_report_updates_road PASSED
tests/test_report_decision_table.py::test_tc_dt07_reverse_direction_updates_same_road PASSED
tests/test_report_decision_table.py::test_tc_dt08_severity_zero_resets_road PASSED
tests/test_report_decision_table.py::test_tc_dt09_reports_accumulate_as_per_spec XFAIL
tests/test_route_api.py::test_tc_r01_shortest_path_matches_hand_calculation[Whitefield-Jayanagar-expected_path0-18.0] PASSED
tests/test_route_api.py::test_tc_r01_shortest_path_matches_hand_calculation[Electronic City-MG Road-expected_path1-17.0] PASSED
tests/test_route_api.py::test_tc_r01_shortest_path_matches_hand_calculation[Koramangala-Jayanagar-expected_path2-7.0] PASSED
tests/test_route_api.py::test_tc_r01_shortest_path_matches_hand_calculation[HSR Layout-Indiranagar-expected_path3-10.0] PASSED
tests/test_route_api.py::test_tc_r01_shortest_path_matches_hand_calculation[BTM Layout-Koramangala-expected_path4-3.0] PASSED
tests/test_route_api.py::test_tc_r02_route_is_symmetric_for_undirected_roads PASSED
tests/test_route_api.py::test_tc_r03_route_edges_match_path PASSED
tests/test_route_api.py::test_tc_r04_route_recalculates_after_congestion PASSED
tests/test_route_api.py::test_tc_r05_missing_source_returns_400 PASSED
tests/test_route_api.py::test_tc_r06_missing_destination_returns_400 PASSED
tests/test_route_api.py::test_tc_r07_empty_source_returns_400 PASSED
tests/test_route_api.py::test_tc_r08_unknown_location_is_rejected PASSED
tests/test_route_api.py::test_tc_r09_wrong_case_location_gives_clear_validation_error XFAIL
tests/test_route_api.py::test_tc_r10_same_source_and_destination_rejected XFAIL
tests/test_smoke.py::test_home_route_is_running PASSED
tests/test_smoke.py::test_graph_has_10_locations_and_13_roads PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Silk Board-0-1.0-LOW] PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Silk Board-1-1.2-LOW] PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Silk Board-2-1.4-MEDIUM] PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Indiranagar-5-1.8333333333333333-MEDIUM] PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Indiranagar-6-2.0-MEDIUM] PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Indiranagar-7-2.1666666666666665-HIGH] PASSED
tests/test_traffic_state.py::test_tc_tr01_ratio_boundaries[Koramangala-Indiranagar-20-4.333333333333333-HIGH] PASSED
tests/test_traffic_state.py::test_tc_st01_road_moves_through_all_states_and_resets PASSED
tests/test_traffic_state.py::test_tc_st02_high_to_medium_directly PASSED
tests/test_traffic_state.py::test_tc_st03_state_visible_in_graph PASSED
tests/test_traffic_state.py::test_tc_tr02_non_json_body_gives_clear_error XFAIL

=========================== short test summary info ============================
XFAIL tests/test_basis_path.py::test_def005_congestion_resets_on_reload - DEF-005: reports are written to graph.json, but README says congestion resets on reload
XFAIL tests/test_report_bva.py::test_tc_bva05_fraction_above_max_rejected - DEF-002: severity 20.5 (above max) is truncated to 20 and accepted
XFAIL tests/test_report_bva.py::test_tc_bva06_fractional_severity_rejected - DEF-003: fractional severity 19.9 is silently truncated to 19
XFAIL tests/test_report_bva.py::test_tc_bva07_boolean_severity_rejected - DEF-004: boolean true is accepted as severity 1
XFAIL tests/test_report_decision_table.py::test_tc_dt09_reports_accumulate_as_per_spec - DEF-001: second report overwrites congestion instead of increasing it
XFAIL tests/test_route_api.py::test_tc_r09_wrong_case_location_gives_clear_validation_error - DEF-006: invalid location reported as 404 'no route found' instead of 400
XFAIL tests/test_route_api.py::test_tc_r10_same_source_and_destination_rejected - DEF-007: backend accepts source == destination (only the frontend blocks it)
XFAIL tests/test_traffic_state.py::test_tc_tr02_non_json_body_gives_clear_error - DEF-008: non-JSON body gives misleading 'from and to are required' error
```

## Run 2 – Selenium UI suite
Command: `python -m pytest -m ui` (Chrome, hosted site https://tourmaline-moxie-575501.netlify.app/)

| Item | Value |
|---|---|
| Date | [DATE OF RUN] |
| Executed by | Anshya Kachroo |
| Tests collected | 12 |
| Passed | [FILL] |
| Failed | [FILL] |
| Duration | [FILL – first run is slower because the Render backend wakes up] |

Paste the console output of the UI run here.
