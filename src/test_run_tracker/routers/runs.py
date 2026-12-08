from fastapi import APIRouter, HTTPException

from test_run_tracker import storage
from test_run_tracker.schemas import RunIn, RunOut

router = APIRouter(
    prefix="/runs"
)

# create a run
@router.post("", status_code=201)
async def create_run(run_detail: RunIn) -> RunOut:
    
    storage.RUN_COUNT = storage.RUN_COUNT + 1
    storage.RUNS[storage.RUN_COUNT] = {
        "run_id": storage.RUN_COUNT,
        **run_detail.model_dump()
    }
    return storage.RUNS[storage.RUN_COUNT]

# get all
@router.get("")
async def read_runs() -> list[RunOut]:
    result = []
    for detail in storage.RUNS.values():
        detail_copy = detail.copy()
        result.append(detail_copy)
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

