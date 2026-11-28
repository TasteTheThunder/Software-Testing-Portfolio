"""Module M2 - Route computation (GET /route, Dijkstra).
Techniques: Equivalence Class Partitioning + expected-path verification. Owner: Member 2."""
import pytest


# ---------- Valid equivalence class: known source and destination ----------

@pytest.mark.parametrize("source, destination, expected_path, expected_cost", [
    ("Whitefield", "Jayanagar", ["Whitefield", "Marathahalli", "Indiranagar", "MG Road", "Jayanagar"], 18.0),
    ("Electronic City", "MG Road", ["Electronic City", "Silk Board", "BTM Layout", "Jayanagar", "MG Road"], 17.0),
    ("Koramangala", "Jayanagar", ["Koramangala", "BTM Layout", "Jayanagar"], 7.0),
    ("HSR Layout", "Indiranagar", ["HSR Layout", "Koramangala", "Indiranagar"], 10.0),
    ("BTM Layout", "Koramangala", ["BTM Layout", "Koramangala"], 3.0),
])
def test_tc_r01_shortest_path_matches_hand_calculation(route, source, destination, expected_path, expected_cost):
    response = route(source, destination)
    assert response.status_code == 200
    body = response.get_json()
    assert body["path"] == expected_path
    assert body["total_cost"] == expected_cost


def test_tc_r02_route_is_symmetric_for_undirected_roads(route):
    forward = route("Whitefield", "Jayanagar").get_json()
    backward = route("Jayanagar", "Whitefield").get_json()
    assert forward["total_cost"] == backward["total_cost"]
    assert forward["path"] == list(reversed(backward["path"]))


def test_tc_r03_route_edges_match_path(route):
    body = route("Electronic City", "MG Road").get_json()
    assert len(body["edges"]) == len(body["path"]) - 1


def test_tc_r04_route_recalculates_after_congestion(route, report):
    # Without traffic, HSR Layout -> Indiranagar goes via Koramangala (cost 10)
    assert route("HSR Layout", "Indiranagar").get_json()["path"][1] == "Koramangala"
    # Heavy traffic on Koramangala - Indiranagar
    assert report("Koramangala", "Indiranagar", 10).status_code == 200
    body = route("HSR Layout", "Indiranagar").get_json()
    assert body["path"] == ["HSR Layout", "Marathahalli", "Indiranagar"]
    assert body["total_cost"] == 11.0


# ---------- Invalid equivalence classes ----------

def test_tc_r05_missing_source_returns_400(client):
    assert client.get("/route?destination=Jayanagar").status_code == 400


def test_tc_r06_missing_destination_returns_400(client):
    assert client.get("/route?source=Jayanagar").status_code == 400


def test_tc_r07_empty_source_returns_400(route):
    assert route("", "Jayanagar").status_code == 400


def test_tc_r08_unknown_location_is_rejected(route):
    assert route("Hebbal", "Jayanagar").status_code in (400, 404)


# ---------- Defects found ----------

@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-006: invalid location reported as 404 'no route found' instead of 400")
def test_tc_r09_wrong_case_location_gives_clear_validation_error(route):
    response = route("koramangala", "Jayanagar")
    assert response.status_code == 400
    assert "location" in response.get_json()["error"].lower()


@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-007: backend accepts source == destination (only the frontend blocks it)")
def test_tc_r10_same_source_and_destination_rejected(route):
    assert route("Jayanagar", "Jayanagar").status_code == 400
