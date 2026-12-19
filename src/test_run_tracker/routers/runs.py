from fastapi import APIRouter, HTTPException, Depends

from test_run_tracker import storage
from test_run_tracker.schemas import RunIn, RunOut, RunSummary
from test_run_tracker import dependencies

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
async def read_runs(runs:dict = Depends(dependencies.get_runs)) -> list[RunOut]:
    result = []
    for detail in runs.values():
        detail_copy = detail.copy()
        result.append(detail_copy)
    return result

# get summary
@router.get("/{run_id}/summary")
async def read_run_summary_by_id(run_id: int, runs: dict = Depends(dependencies.get_runs)) -> RunSummary:
    if run_id not in runs:
        raise HTTPException(status_code=404, detail=f"run id {run_id} not found")
    run_detail = runs.get(run_id)
    output = RunSummary(
        run_id=run_detail["run_id"],
        total=len(run_detail["results"]),
        passed = 0,
        failed=0,
        skipped=0,
        pass_rate=0
    ).model_dump()
    
    # traverse the results
    for result in run_detail["results"]:
        if result["test_outcome"] == "passed":
            output["passed"] += 1
        elif result["test_outcome"] == "failed":
            output["failed"] += 1
        elif result["test_outcome"] == "skipped":
            output["skipped"] += 1
    # calculate pass_rate
    if output["total"] > 0:
        output["pass_rate"] = output["passed"]/output["total"]
    return output
        

# get by id
@router.get("/{run_id}")
async def read_run_by_id(run_id: int, runs: dict = Depends(dependencies.get_runs)) -> RunOut:
    if runs.get(run_id):
        return runs.get(run_id)
    raise HTTPException(status_code=404, detail=f"run with id {run_id} not found")

# delete run by id
@router.delete("/{run_id}", status_code=204)
async def delete_run_by_id(run_id: int):
    if storage.RUNS.get(run_id):
        del storage.RUNS[run_id]
    else:
        raise HTTPException(status_code=404, detail=f"item {run_id} not found")

