from fastapi import APIRouter, HTTPException
from test_run_tracker.storage import RUNS, RUN_COUNT
from pydantic import BaseModel


router = APIRouter(
    prefix="/runs"
)

class RunIn(BaseModel):
    name: str
    result: str

class RunOut(RunIn):
    run_id: int
    


# create a run
@router.post("/", status_code=201)
async def create_run(run_detail: RunIn) -> RunOut:
    global RUN_COUNT
    RUN_COUNT = RUN_COUNT + 1
    RUNS[RUN_COUNT] = {
        "run_id": RUN_COUNT,
        "name": run_detail.name,
        "result": run_detail.result
    }
    return RUNS[RUN_COUNT]

# get all
@router.get("/")
async def read_runs() -> list[RunOut]:
    result = []
    for i, detail in RUNS.items():
        result.append(detail)
    return result

# get by id
@router.get("/{run_id}")
async def read_run_by_id(run_id: int) -> RunOut:
    if RUNS.get(run_id):
        return RUNS.get(run_id)
    raise HTTPException(status_code=404, detail=f"run with id {run_id} not found")

# delete run by id
@router.delete("/{run_id}", status_code=204)
async def delete_run_by_id(run_id: int):
    if RUNS.get(run_id):
        del RUNS[run_id]
    else:
        raise HTTPException(status_code=404, detail=f"item {run_id} not found")

