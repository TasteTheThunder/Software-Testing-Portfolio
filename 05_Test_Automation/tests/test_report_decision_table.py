"""Module M3 - Congestion reporting (POST /report).
Technique: Cause-Effect Decision Table. Owner: Member 3.

Conditions: C1 from/to present, C2 severity is an integer, C3 severity in 0..20, C4 road exists
Rule R1: F - - -  -> 400 "from and to are required"
Rule R2: T F - -  -> 400 "severity must be an integer"
Rule R3: T T F -  -> 400 "severity must be between 0 and 20"
Rule R4: T T T F  -> 404 "edge not found"
Rule R5: T T T T  -> 200, road updated
"""
import pytest


def test_tc_dt01_rule1_missing_from(client):
    response = client.post("/report", json={"to": "Indiranagar", "severity": 5})
    assert response.status_code == 400
    assert response.get_json()["error"] == "from and to are required"


def test_tc_dt02_rule1_missing_to(client):
    assert client.post("/report", json={"from": "Koramangala", "severity": 5}).status_code == 400


def test_tc_dt03_rule2_non_integer_severity(report):
    response = report("Koramangala", "Indiranagar", "high")
    assert response.status_code == 400
    assert response.get_json()["error"] == "severity must be an integer"


def test_tc_dt04_rule3_out_of_range(report):
    assert report("Koramangala", "Indiranagar", 50).status_code == 400


def test_tc_dt05_rule4_roads_not_connected(report):
    response = report("Whitefield", "Jayanagar", 5)
    assert response.status_code == 404
    assert response.get_json()["error"] == "edge not found"


def test_tc_dt06_rule5_valid_report_updates_road(report):
    body = report("Koramangala", "Indiranagar", 10).get_json()
    assert body["congestion_value"] == 10.0
    assert body["current_weight"] == 16.0


def test_tc_dt07_reverse_direction_updates_same_road(report):
    body = report("Indiranagar", "Koramangala", 5).get_json()
    assert body["id"] == "Koramangala-Indiranagar"


def test_tc_dt08_severity_zero_resets_road(report):
    report("Koramangala", "Indiranagar", 15)
    body = report("Koramangala", "Indiranagar", 0).get_json()
    assert body["congestion_value"] == 0.0
    assert body["current_weight"] == body["base_weight"]


@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-001: second report overwrites congestion instead of increasing it")
def test_tc_dt09_reports_accumulate_as_per_spec(report):
    report("Koramangala", "Indiranagar", 10)
    body = report("Koramangala", "Indiranagar", 10).get_json()
    assert body["congestion_value"] == 20.0
