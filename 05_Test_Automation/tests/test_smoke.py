def test_home_route_is_running(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Running" in response.get_json()["message"]


def test_graph_has_10_locations_and_13_roads(client):
    data = client.get("/graph").get_json()
    assert len(data["nodes"]) == 10
    assert len(data["edges"]) == 13