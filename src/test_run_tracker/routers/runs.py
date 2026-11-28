from fastapi import APIRouter
from test_run_tracker.app import runs

router = APIRouter(
    prefix="/runs"
)

# create a run
@router.post("/create")

# get all
@router.get("/")
async def read_runs():
    return runs

# get by id
@router.get("/{run_id: int}")
async def read_run_by_id(run_id: int):
    if runs.get(run_id):
        return {"run_details": runs.get(run_id)}
    