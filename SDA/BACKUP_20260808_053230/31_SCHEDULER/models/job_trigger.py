\"\"\"
JOB TRIGGER - Kich hoat tac vu
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class JobTrigger(BaseModel):
    \"\"\"Trigger cho job\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    job_id: str
    
    # Trigger type
    trigger_type: str = Field(..., description="cron, interval, event, manual, dependency")
    
    # Cron
    cron_expression: Optional[str] = None
    
    # Interval
    interval_seconds: Optional[int] = None
    
    # Event
    event_name: Optional[str] = None
    event_filter: Optional[Dict] = None
    
    # Dependency
    depends_on_job_id: Optional[str] = None
    depends_on_status: Optional[str] = None
    
    # Schedule
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    timezone: str = "Asia/Ho_Chi_Minh"
    
    # Options
    is_active: bool = True
    allow_overlap: bool = False
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    last_triggered: Optional[datetime] = None
    trigger_count: int = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "job_id": "job123",
                "trigger_type": "cron",
                "cron_expression": "0 9 1 * *",
                "created_by": "admin"
            }
        }
