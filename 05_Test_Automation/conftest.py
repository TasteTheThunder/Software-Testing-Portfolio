import os
import sys
import json
import pathlib
import pytest

# Path to the backend of the app under test (the git submodule).
# The mutation-testing script overrides this with a mutated copy via an env variable.
DEFAULT_BACKEND = pathlib.Path(__file__).resolve().parents[1] / "app_under_test" / "backend"
APP_BACKEND = pathlib.Path(os.environ.get("APP_UNDER_TEST_BACKEND", DEFAULT_BACKEND))
sys.path.insert(0, str(APP_BACKEND))

from app import create_app          # noqa: E402
from app import routes              # noqa: E402
from app.services.graph_service import GraphStore  # noqa: E402


@pytest.fixture
def data_file(tmp_path):
    """Temporary copy of graph.json with every road reset to zero congestion."""
    original = APP_BACKEND / "app" / "data" / "graph.json"
    data = json.loads(original.read_text(encoding="utf-8"))
    for edge in data["edges"]:
        edge["congestion_value"] = 0.0
    temp_file = tmp_path / "graph.json"
    temp_file.write_text(json.dumps(data), encoding="utf-8")
    return temp_file


@pytest.fixture
def client(data_file, monkeypatch):
    """Flask test client wired to the temporary graph, so tests never touch the real file."""
    monkeypatch.setattr(GraphStore, "_data_path", lambda self: data_file)
    monkeypatch.setattr(routes, "store", GraphStore())
    return create_app().test_client()


@pytest.fixture
def report(client):
    """Helper: POST /report and return the response."""
    def _report(from_node, to_node, severity):
        return client.post("/report", json={"from": from_node, "to": to_node, "severity": severity})
    return _report


@pytest.fixture
def route(client):
    """Helper: GET /route and return the response."""
    def _route(source, destination):
        return client.get("/route", query_string={"source": source, "destination": destination})
    return _route
