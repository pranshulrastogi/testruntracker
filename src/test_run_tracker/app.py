from fastapi import FastAPI, status, HTTPException
from model import RunCreate, RunGet
import data

app = FastAPI()

counter = 1

@app.post("/runs", status_code = status.HTTP_201_CREATED, response_model = RunGet)
async def create_run(test: RunCreate):
    global counter
    run = RunGet(id=counter, **test.model_dump())
    data.runs[counter] = run
    counter += 1
    return run

@app.get("/runs", status_code = status.HTTP_200_OK, response_model = list[RunGet])
async def get_run(run_status: str|None = None):
    if data.runs:
        if run_status is None:
            return list(data.runs.values())
        else:
            result = list(data.runs.values())
            result = [r for r in result if r.run_status == run_status]
            
            return result
    return []

@app.get("/runs/{id}", status_code=status.HTTP_200_OK, response_model = RunGet)
def get_run_by_id(id: int):
    result = data.runs.get(id, None)
    if result is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f"test by id {id} not found")
    return result

@app.delete("/runs/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_run_by_id(id: int):
    if data.runs.get(id, None) is not None:
        del data.runs[id]