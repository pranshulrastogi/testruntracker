import pytest


@pytest.mark.parametrize("status", ["passed", "failed", "running", "pending"])
def test_create_run(client, status):
    test_name = "test1"
    r = client.post("/runs", json={"name": test_name, "status": status, "results": [{"test_name":"t1", "test_outcome": "failed", "error_message": "error in lookup"},
                                                                                   {"test_name": "t2", "test_outcome": "passed"}]})
    assert r.status_code == 201
    assert r.json() == {"run_id": 1, "name": test_name, "status": status, "results": [
        {"test_name":"t1", "test_outcome": "failed", "error_message": "error in lookup"},
        {"test_name":"t2", "test_outcome": "passed", "error_message": None}]}

def test_get_run_by_id(client):
    # create sample
    r = client.post("/runs", json={"name": "t1", "status": "failed"})
    run_id = r.json()['run_id']

    # get the run by id
    r = client.get(f"/runs/{run_id}")
    assert r.status_code == 200
    assert r.json() == {"run_id": run_id, "name": "t1", "status": "failed", "results":[]}

def test_get_run_by_id_with_result(client):
    from test_run_tracker.schemas import RunIn, TestResult

    test_result_obj1 = TestResult(
        test_name="t1",
        test_outcome="passed",
    )
    test_result_obj2 = TestResult(
        test_name="t2",
        test_outcome="failed",
        error_message="invalid data"
    )

    run_in_obj = RunIn(
        name="run1",
        status="passed",
        results=[
            test_result_obj1.model_dump(),
            test_result_obj2.model_dump()
        ]
    )

    r = client.post("/runs", json=run_in_obj.model_dump())
    assert r.status_code == 201
    r_id = r.json()['run_id']
    r = client.get(f"/runs/{r_id}")
    assert r.status_code == 200


    run_out_obj = {"run_id": r_id, **run_in_obj.model_dump()}
    assert r.json() == run_out_obj

def test_get_run_empty(client):
    r = client.get("/runs")
    assert r.status_code == 200
    assert r.json() == []

def test_get_runs_all(client):
    r = client.post("/runs", json={"name": "t1", "status": "passed"})
    s = client.post("/runs", json={"name": "t2", "status": "failed"})
    assert r.status_code == 201
    assert s.status_code == 201
    t = client.get("/runs")
    assert len(t.json()) == 2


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

def test_empty_name(client):
    r = client.post("/runs", json={"name":"", "status": "passed"})
    assert r.status_code == 422

def test_no_result(client):
    r = client.post("/runs", json={"name": "run1", "status": "running", "results": []})
    assert r.status_code == 201
    assert r.json() == {"name": "run1", "status": "running", "results": [], "run_id": 1}

def test_invalid_result(client):
    r = client.post("/runs", json={"name": "run1", "status": "running", "results": [
        {"test_name": "t1", "test_outcome": "hello"}
    ]})
    assert r.status_code == 422

def test_extra_input(client):
    r = client.post("/runs", json={"name": "run1", "status": "running", "result": []})
    assert r.status_code == 422