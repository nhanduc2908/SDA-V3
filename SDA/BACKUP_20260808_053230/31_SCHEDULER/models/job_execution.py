\"\"\"
JOB EXECUTION - Thuc thi tac vu
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class JobExecution(BaseModel):
    \"\"\"Thực thi job\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    instance_id: str
    job_id: str
    
    # Execution info
    executor: str = Field(..., description="scheduler, worker, manual")
    worker_id: Optional[str] = None
    
    # Status
    status: str = Field(default="starting", description="starting, running, completed, failed, killed")
    
    # Output
    stdout: Optional[str] = None
    stderr: Optional[str] = None
    logs: List[str] = Field(default_factory=list)
    
    # Performance
    start_time: datetime = Field(default_factory=datetime.now)
    end_time: Optional[datetime] = None
    duration_ms: int = 0
    
    # Resource usage
    cpu_usage: float = 0
    memory_usage: float = 0
    
    # Result
    result: Optional[Any] = None
    error: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "instance_id": "inst123",
                "job_id": "job123",
                "executor": "scheduler",
                "status": "running",
                "start_time": "2024-12-01T09:00:00"
            }
        }
