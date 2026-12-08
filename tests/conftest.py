import pytest
from fastapi.testclient import TestClient

from test_run_tracker import storage
from test_run_tracker.app import app


@pytest.fixture(autouse=True)
def reset_storage():
    storage.RUNS.clear()
    storage.RUN_COUNT = 0

@pytest.fixture
def client():
    return TestClient(app=app)

