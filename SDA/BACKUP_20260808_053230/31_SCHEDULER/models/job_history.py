\"\"\"
JOB HISTORY - Lich su tac vu
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class JobHistory(BaseModel):
    \"\"\"Lịch sử job\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    job_id: str
    job_name: str
    
    # Event
    event_type: str = Field(..., description="created, updated, scheduled, started, completed, failed, cancelled")
    event_description: str
    
    # Details
    details: Dict[str, Any] = Field(default_factory=dict)
    changes: Dict[str, Any] = Field(default_factory=dict)
    
    # Actor
    actor: str
    actor_role: Optional[str] = None
    
    # Timestamp
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "job_id": "job123",
                "job_name": "Monthly Report",
                "event_type": "completed",
                "event_description": "Job completed successfully",
                "actor": "scheduler"
            }
        }
