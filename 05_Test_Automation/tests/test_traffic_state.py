"""Module M4 - Traffic classification.
Techniques: BVA on congestion ratio thresholds + State Transition testing. Owner: Member 4.

Specification (README): ratio = current_weight / base_weight
    ratio <= 1.2 -> LOW,  ratio <= 2.0 -> MEDIUM,  ratio > 2.0 -> HIGH
"""
import pytest


def classify(ratio):
    """Test oracle written from the specification, not copied from the app code."""
    if ratio <= 1.2:
        return "LOW"
    if ratio <= 2.0:
        return "MEDIUM"
    return "HIGH"


def road_level(report, from_node, to_node, severity):
    body = report(from_node, to_node, severity).get_json()
    return classify(body["current_weight"] / body["base_weight"])


# ---------- BVA on ratio boundaries ----------
# Koramangala - Silk Board has base 5: severity 1 -> ratio exactly 1.2
# Koramangala - Indiranagar has base 6: severity 6 -> ratio exactly 2.0

@pytest.mark.parametrize("from_node, to_node, severity, expected_ratio, expected_level", [
    ("Koramangala", "Silk Board", 0, 1.0, "LOW"),
    ("Koramangala", "Silk Board", 1, 1.2, "LOW"),          # on LOW/MEDIUM boundary
    ("Koramangala", "Silk Board", 2, 1.4, "MEDIUM"),       # just above boundary
    ("Koramangala", "Indiranagar", 5, 11 / 6, "MEDIUM"),   # just below boundary
    ("Koramangala", "Indiranagar", 6, 2.0, "MEDIUM"),      # on MEDIUM/HIGH boundary
    ("Koramangala", "Indiranagar", 7, 13 / 6, "HIGH"),     # just above boundary
    ("Koramangala", "Indiranagar", 20, 26 / 6, "HIGH"),    # maximum severity
])
def test_tc_tr01_ratio_boundaries(report, from_node, to_node, severity, expected_ratio, expected_level):
    body = report(from_node, to_node, severity).get_json()
    ratio = body["current_weight"] / body["base_weight"]
    assert ratio == pytest.approx(expected_ratio)
    assert classify(ratio) == expected_level


# ---------- State transition: LOW -> MEDIUM -> HIGH -> LOW ----------

def test_tc_st01_road_moves_through_all_states_and_resets(report):
    road = ("Koramangala", "Indiranagar")   # base 6
    assert road_level(report, *road, 0) == "LOW"
    assert road_level(report, *road, 4) == "MEDIUM"
    assert road_level(report, *road, 12) == "HIGH"
    assert road_level(report, *road, 0) == "LOW"


def test_tc_st02_high_to_medium_directly(report):
    road = ("Koramangala", "Indiranagar")
    road_level(report, *road, 12)
    assert road_level(report, *road, 3) == "MEDIUM"


def test_tc_st03_state_visible_in_graph(client, report):
    report("Koramangala", "Indiranagar", 12)
    edge = next(e for e in client.get("/graph").get_json()["edges"] if e["id"] == "Koramangala-Indiranagar")
    assert classify(edge["current_weight"] / edge["base_weight"]) == "HIGH"


# ---------- Defect found ----------

@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-008: non-JSON body gives misleading 'from and to are required' error")
def test_tc_tr02_non_json_body_gives_clear_error(client):
    response = client.post("/report", data="severity=10", content_type="text/plain")
    assert response.status_code == 400
    assert "json" in response.get_json()["error"].lower()
