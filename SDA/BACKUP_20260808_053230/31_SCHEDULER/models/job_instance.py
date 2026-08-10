\"\"\"
JOB INSTANCE - The hien tac vu
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class JobInstance(BaseModel):
    \"\"\"Instance của job\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    job_id: str
    job_name: str
    job_group: str
    
    # Execution context
    parameters: Dict[str, Any] = Field(default_factory=dict)
    environment: Dict[str, str] = Field(default_factory=dict)
    
    # Status
    status: str = Field(default="pending", description="pending, running, completed, failed, cancelled, timeout")
    progress: int = 0
    
    # Timing
    scheduled_time: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    duration_seconds: float = 0
    
    # Result
    result: Optional[Any] = None
    error: Optional[str] = None
    exit_code: Optional[int] = None
    
    # Retry
    retry_count: int = 0
    max_retries: int = 3
    
    # Trigger
    triggered_by: str = Field(default="scheduler", description="scheduler, user, api")
    trigger_user: Optional[str] = None
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "job_id": "job123",
                "job_name": "Monthly Report",
                "job_group": "report",
                "status": "running",
                "scheduled_time": "2024-12-01T09:00:00",
                "parameters": {"report_id": "monthly_sales"}
            }
        }
