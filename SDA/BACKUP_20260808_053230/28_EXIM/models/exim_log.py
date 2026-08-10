\"\"\"
EXIM LOG - Log xuất nhập
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class EximLog(BaseModel):
    \"\"\"Model log xuất/nhập\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    job_id: str
    job_name: str
    job_type: str  # export, import
    
    # Log info
    level: str = Field(default=\"INFO\", description=\"INFO, WARNING, ERROR, DEBUG\")
    message: str
    details: Dict[str, Any] = Field(default_factory=dict)
    
    # Record info
    record_index: Optional[int] = None
    record_data: Optional[Dict[str, Any]] = None
    
    # Error info
    error_type: Optional[str] = None
    error_stack: Optional[str] = None
    
    # Timestamp
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "job_id": "job123",
                "job_name": "Customer Export",
                "job_type": "export",
                "level": "INFO",
                "message": "Export started"
            }
        }
