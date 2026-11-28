"""White-box Basis Path Testing of routes.report_congestion(). Owner: Member 1.

Decision nodes: D1 missing from/to, D2 int() conversion fails, D3 severity out of range,
D4 road not found.  P = 4  ->  V(G) = P + 1 = 5 independent paths.
"""
import json
import pytest
from app.services.graph_service import GraphStore


def test_path1_missing_fields(client):
    assert client.post("/report", json={"severity": 5}).status_code == 400


def test_path2_conversion_fails(report):
    assert report("Koramangala", "Indiranagar", "ten").status_code == 400


def test_path3_out_of_range(report):
    assert report("Koramangala", "Indiranagar", -5).status_code == 400


def test_path4_road_not_found(report):
    assert report("Whitefield", "Electronic City", 5).status_code == 404


def test_path5_valid_update(report):
    response = report("BTM Layout", "Silk Board", 8)
    assert response.status_code == 200
    assert response.get_json()["current_weight"] == 10.0


@pytest.mark.defect
@pytest.mark.xfail(strict=True, reason="DEF-005: reports are written to graph.json, but README says congestion resets on reload")
def test_def005_congestion_resets_on_reload(report, data_file, monkeypatch):
    report("Koramangala", "Indiranagar", 15)
    monkeypatch.setattr(GraphStore, "_data_path", lambda self: data_file)
    reloaded = GraphStore().get_graph()
    edge = next(e for e in reloaded["edges"] if e["id"] == "Koramangala-Indiranagar")
    assert edge["congestion_value"] == 0.0
