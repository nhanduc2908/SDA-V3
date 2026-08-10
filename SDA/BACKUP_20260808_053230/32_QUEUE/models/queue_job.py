\"\"\"
QUEUE JOB - Cong viec trong hang doi
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class QueueJob(BaseModel):
    \"\"\"Job trong queue\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    
    # Job type
    job_type: str = Field(..., description="python, shell, http, sql, report, export, email, custom")
    
    # Queue config
    queue_name: str = Field(default="default")
    priority: int = Field(default=5, ge=0, le=10)
    max_retries: int = 3
    retry_delay: int = 60
    
    # Timeout
    timeout_seconds: int = 3600
    expires_after: int = 86400  # 24 hours
    
    # Dependencies
    depends_on_jobs: List[str] = Field(default_factory=list)
    is_blocking: bool = False
    
    # Parameters
    parameters: Dict[str, Any] = Field(default_factory=dict)
    
    # Status
    is_active: bool = True
    is_recurring: bool = False
    recurring_pattern: Optional[str] = None
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Statistics
    total_runs: int = 0
    successful_runs: int = 0
    failed_runs: int = 0
    last_run: Optional[datetime] = None
    avg_duration: float = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Process Report",
                "description": "Process and generate report from queue",
                "job_type": "report",
                "queue_name": "report_processing",
                "priority": 8,
                "created_by": "admin"
            }
        }
