\"\"\"
JOB DEFINITION - Dinh nghia tac vu
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class JobDefinition(BaseModel):
    \"\"\"Định nghĩa job\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    group: str = Field(default="default", description="default, report, export, notification, maintenance")
    
    # Job info
    job_type: str = Field(..., description="python, shell, http, sql, report, export, email")
    module: Optional[str] = None  # Python module path
    function: Optional[str] = None  # Function name
    command: Optional[str] = None  # Shell command
    url: Optional[str] = None  # HTTP URL
    sql: Optional[str] = None  # SQL query
    
    # Schedule
    schedule_type: str = Field(default="cron", description="cron, interval, once")
    cron_expression: Optional[str] = None
    interval_seconds: Optional[int] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    
    # Execution
    timeout_seconds: int = 3600  # 1 hour default
    max_retries: int = 3
    retry_delay_seconds: int = 60
    
    # Priority
    priority: str = Field(default="normal", description="low, normal, high, critical")
    concurrency: int = 1  # Max concurrent executions
    
    # Parameters
    parameters: Dict[str, Any] = Field(default_factory=dict)
    environment: Dict[str, str] = Field(default_factory=dict)
    
    # Notifications
    notify_on_start: bool = False
    notify_on_success: bool = True
    notify_on_failure: bool = True
    notify_recipients: List[str] = Field(default_factory=list)
    
    # Status
    is_active: bool = True
    is_system: bool = False
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    last_run: Optional[datetime] = None
    next_run: Optional[datetime] = None
    run_count: int = 0
    success_count: int = 0
    failure_count: int = 0
    
    @validator('job_type')
    def validate_job_type(cls, v):
        allowed = ['python', 'shell', 'http', 'sql', 'report', 'export', 'email', 'custom']
        if v not in allowed:
            raise ValueError(f'Job type must be one of: {", ".join(allowed)}')
        return v
    
    @validator('schedule_type')
    def validate_schedule_type(cls, v):
        allowed = ['cron', 'interval', 'once']
        if v not in allowed:
            raise ValueError(f'Schedule type must be one of: {", ".join(allowed)}')
        return v
    
    @validator('priority')
    def validate_priority(cls, v):
        allowed = ['low', 'normal', 'high', 'critical']
        if v not in allowed:
            raise ValueError(f'Priority must be one of: {", ".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Generate Monthly Report",
                "description": "Generate monthly sales report automatically",
                "group": "report",
                "job_type": "report",
                "schedule_type": "cron",
                "cron_expression": "0 9 1 * *",
                "parameters": {"report_id": "monthly_sales"},
                "created_by": "admin"
            }
        }
