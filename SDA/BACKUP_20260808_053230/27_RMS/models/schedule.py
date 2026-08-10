\"\"\"
SCHEDULE MODEL - Model lich bao cao
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class Schedule(BaseModel):
    \"\"\"Model lịch báo cáo\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    report_id: str = Field(..., description="ID bao cao")
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    
    # Cron expression
    cron_expression: str = Field(..., description="Cron expression")
    timezone: str = "Asia/Ho_Chi_Minh"
    
    # Options
    is_active: bool = True
    send_email: bool = True
    export_format: str = "pdf"
    recipients: List[str] = Field(default_factory=list)
    cc_recipients: List[str] = Field(default_factory=list)
    bcc_recipients: List[str] = Field(default_factory=list)
    
    # Parameters
    parameters: dict = Field(default_factory=dict)
    
    # Execution
    last_run: Optional[datetime] = None
    last_success: Optional[datetime] = None
    last_error: Optional[str] = None
    next_run: Optional[datetime] = None
    run_count: int = 0
    success_count: int = 0
    error_count: int = 0
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    @validator('cron_expression')
    def validate_cron(cls, v):
        import croniter
        if not croniter.croniter.is_valid(v):
            raise ValueError(f'Invalid cron expression: {v}')
        return v
    
    @validator('export_format')
    def validate_format(cls, v):
        allowed = ['pdf', 'excel', 'csv', 'html', 'json', 'xml']
        if v not in allowed:
            raise ValueError(f'Format must be one of: {", ".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "report_id": "abc123",
                "name": "Monthly Sales Report",
                "cron_expression": "0 9 1 * *",
                "export_format": "pdf",
                "recipients": ["admin@example.com"],
                "created_by": "admin"
            }
        }
