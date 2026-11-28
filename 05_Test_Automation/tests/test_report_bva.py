"""Module M3 - Congestion reporting (POST /report).
Technique: Boundary Value Analysis on severity (valid range 0..20). Owner: Member 3."""
import pytest

ROAD = ("Koramangala", "Indiranagar")


# ---------- Valid boundaries: min, min+, nominal, max-, max ----------

@pytest.mark.parametrize("severity", [0, 1, 10, 19, 20])
def test_tc_bva01_valid_severity_accepted(report, severity):
    response = report(*ROAD, severity)
    assert response.status_code == 200
    assert response.get_json()["congestion_value"] == severity


# ---------- Invalid boundaries: min-1, max+1 ----------

@pytest.mark.parametrize("severity", [-1, 21])
def test_tc_bva02_out_of_range_severity_rejected(report, severity):
    response = report(*ROAD, severity)
    assert response.status_code == 400
    assert "between 0 and 20" in response.get_json()["error"]


# ---------- Robustness: wrong data types ----------

def test_tc_bva03_text_severity_rejected(report):
    assert report(*ROAD, "abc").status_code == 400


def test_tc_bva04_rejected_report_does_not_change_road(client, report):
    report(*ROAD, 21)
    edge = next(e for e in client.get("/graph").get_json()["edges"] if e["id"] == "Koramangala-Indiranagar")
    assert edge["congestion_value"] == 0.0


# ---------- Defects found ----------

@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-002: severity 20.5 (above max) is truncated to 20 and accepted")
def test_tc_bva05_fraction_above_max_rejected(report):
    assert report(*ROAD, 20.5).status_code == 400


@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-003: fractional severity 19.9 is silently truncated to 19")
def test_tc_bva06_fractional_severity_rejected(report):
    assert report(*ROAD, 19.9).status_code == 400


@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-004: boolean true is accepted as severity 1")
def test_tc_bva07_boolean_severity_rejected(report):
    assert report(*ROAD, True).status_code == 400
