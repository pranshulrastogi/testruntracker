from fastapi import FastAPI


app = FastAPI()

@app.get("/")
async def index():
    return "Hello to test run tracker"