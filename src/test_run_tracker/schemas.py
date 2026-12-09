from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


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
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1)
    status: RunStatus
    results: list[TestResult] = []
    branch: str|None = None

class RunOut(RunIn):
    run_id: int

class RunSummary(BaseModel):
    run_id: int
    total: int
    passed: int
    failed: int
    skipped: int
    pass_rate: float