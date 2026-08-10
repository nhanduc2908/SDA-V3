\"\"\"
SCRIPT EXECUTION - Model thuc thi script
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class ScriptExecution(BaseModel):
    \"\"\"Model thực thi script\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    script_id: str
    script_code: str
    script_name: str
    script_version: str = "1.0.0"
    
    # Execution info
    execution_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    status: str = Field(default="pending", description="pending, running, completed, failed, timeout, cancelled")
    
    # Input
    parameters: Dict[str, Any] = Field(default_factory=dict)
    inputs: Dict[str, Any] = Field(default_factory=dict)
    environment: Dict[str, str] = Field(default_factory=dict)
    
    # Output
    output: Optional[str] = None
    result: Optional[Any] = None
    error: Optional[str] = None
    traceback: Optional[str] = None
    
    # Performance
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    duration: float = 0.0
    memory_used: float = 0.0
    cpu_used: float = 0.0
    
    # Context
    user: str
    source: str = Field(default="api", description="api, scheduler, cli, webhook, trigger")
    ip_address: Optional[str] = None
    
    # Retry
    retry_count: int = 0
    max_retry: int = 3
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "script_id": "scr123",
                "script_code": "data_export",
                "parameters": {"format": "csv"},
                "user": "admin"
            }
        }
