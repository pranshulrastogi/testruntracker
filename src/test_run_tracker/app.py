from fastapi import FastAPI

from test_run_tracker.routers import runs

app = FastAPI()


app.include_router(runs.router)

@app.get("/")
async def index():
    return "Hello to test run tracker"