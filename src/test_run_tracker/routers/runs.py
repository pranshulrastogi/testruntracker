from fastapi import APIRouter, HTTPException
from test_run_tracker import storage
from pydantic import BaseModel, Field
from enum import Enum

router = APIRouter(
    prefix="/runs"
)

class TestOutcome(str, Enum):
    passed = "passed"
    failed = "failed"
    skipped = "skipped"

class TestResult(BaseModel):
    test_name: str = Field(min_length=1)
    test_outcome: TestOutcome
    error_message: str | None = None

class RunStatus(str, Enum):
    pending = "pending"
    running = "running"
    passed = "passed"
    failed = "failed"


class RunIn(BaseModel):
    name: str = Field(min_length=1)
    status: RunStatus
    result: list[TestResult] = []

class RunOut(RunIn):
    run_id: int


# create a run
@router.post("", status_code=201)
async def create_run(run_detail: RunIn) -> RunOut:
    
    storage.RUN_COUNT = storage.RUN_COUNT + 1
    storage.RUNS[storage.RUN_COUNT] = {
        "run_id": storage.RUN_COUNT,
        "name": run_detail.name,
        "status": run_detail.status,
        "result": []
    }
    for test in run_detail.result:
        storage.RUNS[storage.RUN_COUNT]["result"].append(test)
        
    return storage.RUNS[storage.RUN_COUNT]

# get all
@router.get("")
async def read_runs() -> list[RunOut]:
    result = []
    for i, detail in storage.RUNS.items():
        result.append(detail)
    return result

# get by id
@router.get("/{run_id}")
async def read_run_by_id(run_id: int) -> RunOut:
    if storage.RUNS.get(run_id):
        return storage.RUNS.get(run_id)
    raise HTTPException(status_code=404, detail=f"run with id {run_id} not found")

# delete run by id
@router.delete("/{run_id}", status_code=204)
async def delete_run_by_id(run_id: int):
    if storage.RUNS.get(run_id):
        del storage.RUNS[run_id]
    else:
        raise HTTPException(status_code=404, detail=f"item {run_id} not found")

