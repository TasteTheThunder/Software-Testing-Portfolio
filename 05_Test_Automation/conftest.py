import sys
import json
import pathlib
import pytest

# Path to the backend of the app under test (the submodule)
APP_BACKEND = pathlib.Path(__file__).resolve().parents[1] / "app_under_test" / "backend"
sys.path.insert(0, str(APP_BACKEND))

from app import create_app          # noqa: E402
from app import routes              # noqa: E402
from app.services.graph_service import GraphStore  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Flask test client that uses a temporary copy of graph.json,
    with all congestion reset to 0, so tests never touch the real file."""
    original = APP_BACKEND / "app" / "data" / "graph.json"
    data = json.loads(original.read_text(encoding="utf-8"))
    for edge in data["edges"]:
        edge["congestion_value"] = 0.0
    temp_file = tmp_path / "graph.json"
    temp_file.write_text(json.dumps(data), encoding="utf-8")

    monkeypatch.setattr(GraphStore, "_data_path", lambda self: temp_file)
    monkeypatch.setattr(routes, "store", GraphStore())
    return create_app().test_client()