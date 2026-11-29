# from conftest import client
import pytest
from fastapi.testclient import TestClient
from test_run_tracker.app import app
from test_run_tracker import storage

# @pytest.fixture(autouse=True)
# def reset_storage():
#     storage.RUNS.clear()
#     storage.RUN_COUNT = 0

@pytest.fixture
def client():
    return TestClient(app=app)

def test_create_run(client):
    for i in range(10):
        test_name = f"test{i}"
        test_result = "pass" if i%2==0 else "fail"

        r = client.post("/runs", json={"name": test_name, "result": test_result})
        assert r.status_code == 201
        assert r.json() == {"run_id": i+1, "name": test_name, "result": test_result}


def test_get_missing_run_returns_404(client):
    r = client.get("/runs/99")
    assert r.status_code == 404

def test_delete_run(client):
    r = client.delete("/runs/10")
    assert r.status_code == 204

def test_delete_twice(client):
    r = client.delete("/runs/10")
    assert r.status_code == 404