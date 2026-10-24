from pydantic import BaseModel
from datetime import datetime

class RunCreate(BaseModel):
    name: str
    run_status: str
    duration: float
    timestamp: datetime

class RunGet(RunCreate):
    id: int