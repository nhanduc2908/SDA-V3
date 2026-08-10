\"\"\"
INTEGRATION - Model tich hop
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class Integration(BaseModel):
    \"\"\"Model tích hợp\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = Field(None, max_length=500)
    
    # Integration type
    integration_type: str = Field(..., description="api, database, file, message, event")
    direction: str = Field(..., description="inbound, outbound, bidirectional")
    
    # Source
    source_system: str
    source_type: str = Field(..., description="database, api, file, queue, topic")
    source_config: Dict[str, Any] = Field(default_factory=dict)
    
    # Target
    target_system: str
    target_type: str = Field(..., description="database, api, file, queue, topic")
    target_config: Dict[str, Any] = Field(default_factory=dict)
    
    # Data mapping
    mapping: Dict[str, str] = Field(default_factory=dict)
    transformation: List[Dict[str, Any]] = Field(default_factory=list)
    validation_rules: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Schedule
    is_scheduled: bool = False
    schedule: Optional[str] = None
    frequency: Optional[str] = None
    
    # Status
    status: str = Field(default="active", description="active, inactive, error, paused")
    is_active: bool = True
    last_run: Optional[datetime] = None
    last_success: Optional[datetime] = None
    last_error: Optional[str] = None
    
    # Statistics
    run_count: int = 0
    success_count: int = 0
    error_count: int = 0
    total_records: int = 0
    avg_duration: float = 0.0
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    version: int = 1
    
    @validator('integration_type')
    def validate_integration_type(cls, v):
        allowed = ['api', 'database', 'file', 'message', 'event', 'custom']
        if v not in allowed:
            raise ValueError(f'Integration type must be one of: {\", \".join(allowed)}')
        return v
    
    @validator('direction')
    def validate_direction(cls, v):
        allowed = ['inbound', 'outbound', 'bidirectional']
        if v not in allowed:
            raise ValueError(f'Direction must be one of: {\", \".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Customer Sync",
                "code": "CUST_SYNC",
                "integration_type": "api",
                "direction": "outbound",
                "source_system": "ERP",
                "target_system": "CRM",
                "created_by": "admin"
            }
        }
