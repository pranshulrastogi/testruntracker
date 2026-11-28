from fastapi import FastAPI


app = FastAPI()

runs = {}

@app.get("/")
async def index():
    return "Hello to test run tracker"