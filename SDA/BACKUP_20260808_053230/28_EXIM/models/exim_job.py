\"\"\"
EXIM JOB - Model công việc xuất nhập
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class EximJob(BaseModel):
    \"\"\"Model công việc xuất/nhập\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    type: str = Field(..., description=\"export, import\")
    
    # Source/Target
    source_type: str = Field(..., description=\"database, file, api, csv, excel, json, xml\")
    source_config: Dict[str, Any] = Field(default_factory=dict)
    source_path: Optional[str] = None
    
    target_type: str = Field(..., description=\"database, file, api, csv, excel, json, xml\")
    target_config: Dict[str, Any] = Field(default_factory=dict)
    target_path: Optional[str] = None
    
    # Data mapping
    mapping: Dict[str, str] = Field(default_factory=dict)
    transformations: List[Dict[str, Any]] = Field(default_factory=list)
    validation_rules: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Filters
    filters: Dict[str, Any] = Field(default_factory=dict)
    query: Optional[str] = None
    columns: List[str] = Field(default_factory=list)
    
    # Options
    batch_size: int = Field(default=1000, ge=1, le=10000)
    timeout: int = Field(default=3600, ge=60)
    retry_count: int = Field(default=3, ge=0, le=10)
    retry_delay: int = Field(default=60, ge=10)
    
    # Status
    status: str = Field(default=\"pending\", description=\"pending, running, completed, failed, cancelled, paused\")
    progress: int = Field(default=0, ge=0, le=100)
    total_records: int = 0
    processed_records: int = 0
    success_records: int = 0
    error_records: int = 0
    skipped_records: int = 0
    
    # Errors
    errors: List[Dict[str, Any]] = Field(default_factory=list)
    error_message: Optional[str] = None
    error_count: int = 0
    
    # Schedule
    is_scheduled: bool = False
    schedule: Optional[str] = None  # Cron expression
    recipients: List[str] = Field(default_factory=list)
    notification_emails: List[str] = Field(default_factory=list)
    
    # Metadata
    created_by: str = Field(..., description=\"Nguoi tao\")
    created_at: datetime = Field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    updated_at: datetime = Field(default_factory=datetime.now)
    last_execution: Optional[datetime] = None
    
    # Statistics
    execution_count: int = 0
    success_count: int = 0
    failure_count: int = 0
    average_duration: float = 0.0
    
    # Version
    version: int = 1
    
    @validator('type')
    def validate_type(cls, v):
        allowed = ['export', 'import']
        if v not in allowed:
            raise ValueError(f'Type must be one of: {\", \".join(allowed)}')
        return v
    
    @validator('source_type', 'target_type')
    def validate_data_type(cls, v):
        allowed = ['database', 'file', 'api', 'csv', 'excel', 'json', 'xml', 'sql', 'ftp', 's3']
        if v not in allowed:
            raise ValueError(f'Data type must be one of: {\", \".join(allowed)}')
        return v
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['pending', 'running', 'completed', 'failed', 'cancelled', 'paused']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {\", \".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Export Customer Data",
                "type": "export",
                "source_type": "database",
                "target_type": "excel",
                "created_by": "admin",
                "batch_size": 500,
                "is_scheduled": False
            }
        }
