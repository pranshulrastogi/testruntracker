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

class RunOut(RunIn):
    run_id: int