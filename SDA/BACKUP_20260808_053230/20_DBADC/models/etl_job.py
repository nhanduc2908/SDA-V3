\"\"\"
ETL JOB MODEL - Model ETL Job
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class ETLJob(BaseModel):
    \"\"\"Model ETL Job\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    
    # Configuration
    source: Dict[str, Any]
    target: Dict[str, Any]
    transformations: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Schedule
    schedule: Optional[str] = None  # cron expression
    frequency: Optional[str] = None  # daily, weekly, monthly, realtime
    
    # Status
    status: str = "pending"  # pending, running, completed, failed
    is_active: bool = True
    
    # Statistics
    total_rows: int = 0
    failed_rows: int = 0
    last_run: Optional[datetime] = None
    next_run: Optional[datetime] = None
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    created_by: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "sync_user_data",
                "source": {"type": "postgresql", "table": "users"},
                "target": {"type": "data_warehouse", "table": "dim_users"},
                "frequency": "daily",
                "transformations": [
                    {"type": "clean", "field": "email"},
                    {"type": "convert", "field": "created_at", "format": "timestamp"}
                ]
            }
        }
