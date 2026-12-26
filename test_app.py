import importlib
import app as app_module


def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    monkeypatch.setenv("GREETING", "Hello Test")
    importlib.reload(app_module)

    client = app_module.app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Hello Test! Visits: 1" in response.data