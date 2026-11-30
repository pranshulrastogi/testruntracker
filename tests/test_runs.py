import pytest

@pytest.mark.parametrize("status", ["passed", "failed", "running", "pending"])
def test_create_run(client, status):
    test_name = f"test1"
    test_status = status
    r = client.post("/runs", json={"name": test_name, "status": status})
    assert r.status_code == 201
    assert r.json() == {"run_id": 1, "name": test_name, "status": status}


def test_get_missing_run_returns_404(client):
    r = client.get("/runs/99")
    assert r.status_code == 404

def test_delete_run(client):
    r = client.post("/runs", json={"name": "test1", "status": "passed"})
    r = client.delete("/runs/1")
    assert r.status_code == 204

def test_delete_twice(client):
    r = client.post("/runs", json={"name": "test1", "status": "passed"})

    r = client.delete("/runs/1")
    assert r.status_code == 204
    r = client.delete("/runs/1")
    assert r.status_code == 404

@pytest.mark.parametrize("invalid_status", ["1", "hello", "passe", "failed ", "######"])
def test_invalid_status(client, invalid_status):
    r = client.post("/runs", json={"name": "test1", "status": invalid_status})
    assert r.status_code == 422

