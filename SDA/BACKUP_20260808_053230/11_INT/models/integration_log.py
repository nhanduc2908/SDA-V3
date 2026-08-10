\"\"\"
INTEGRATION LOG - Model log tich hop
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class IntegrationLog(BaseModel):
    \"\"\"Model log tích hợp\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    integration_id: str
    integration_name: str
    integration_code: str
    
    # Log info
    level: str = Field(default="INFO", description="INFO, WARNING, ERROR, DEBUG")
    message: str
    details: Dict[str, Any] = Field(default_factory=dict)
    
    # Data info
    total_records: int = 0
    success_records: int = 0
    error_records: int = 0
    skipped_records: int = 0
    
    # Duration
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    duration: float = 0.0
    
    # Error
    error_type: Optional[str] = None
    error_stack: Optional[str] = None
    
    # Status
    status: str = Field(default="success", description="success, failed, partial")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    created_by: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "integration_id": "int123",
                "integration_name": "Customer Sync",
                "level": "INFO",
                "message": "Integration completed successfully",
                "total_records": 100,
                "success_records": 100
            }
        }
