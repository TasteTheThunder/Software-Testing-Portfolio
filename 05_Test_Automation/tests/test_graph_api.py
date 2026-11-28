"""Module M1 - Graph loading (GET /graph). Owner: Member 2."""

EXPECTED_NODES = {
    "Koramangala", "BTM Layout", "Indiranagar", "MG Road", "Electronic City",
    "Silk Board", "Whitefield", "Marathahalli", "HSR Layout", "Jayanagar",
}


def test_tc_g01_graph_returns_200(client):
    assert client.get("/graph").status_code == 200


def test_tc_g02_graph_contains_all_10_locations(client):
    nodes = client.get("/graph").get_json()["nodes"]
    assert set(nodes) == EXPECTED_NODES


def test_tc_g03_graph_contains_13_roads(client):
    assert len(client.get("/graph").get_json()["edges"]) == 13


def test_tc_g04_every_road_connects_known_locations(client):
    data = client.get("/graph").get_json()
    for edge in data["edges"]:
        assert edge["from"] in data["nodes"]
        assert edge["to"] in data["nodes"]


def test_tc_g05_current_weight_equals_base_plus_congestion(client):
    for edge in client.get("/graph").get_json()["edges"]:
        assert edge["current_weight"] == edge["base_weight"] + edge["congestion_value"]


def test_tc_g06_base_weights_are_positive(client):
    for edge in client.get("/graph").get_json()["edges"]:
        assert edge["base_weight"] > 0
