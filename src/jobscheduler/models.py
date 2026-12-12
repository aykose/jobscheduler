from enum import Enum
from dataclasses import dataclass, field
from pathlib import Path
from datetime import datetime


DEFAULT_TIMEOUT = 3600


class JobStatus(Enum):
    WAITING = "waiting"
    RUNNING = "running"
    SUCCESS = "success"
    ERROR = "error"
    TIMEOUT = "timeout"


@dataclass(frozen=True)
class JobDefinition:
    name: str
    command: list[str]
    workdir: Path | None = None
    schedule: str | None = None
    depends_on: list[str] = field(default_factory=list)
    timeout: int = DEFAULT_TIMEOUT
    retries: int = 0


@dataclass(frozen=True)
class RunResult:
    job_name: str
    attempt: int
    status: JobStatus
    started_at: datetime
    ended_at: datetime
    log_path: Path
    exit_code: int | None = None
