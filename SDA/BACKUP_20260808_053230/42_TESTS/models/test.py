\"\"\"
TEST MODEL - Model test
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Test(BaseModel):
    \"\"\"Model test\"\"\"
    
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    type: str  # unit, integration, e2e, performance, security, api, ui
    
    # Status
    status: str = "pending"  # pending, running, passed, failed, skipped
    
    # Duration
    duration: float = 0.0
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Results
    passed: int = 0
    failed: int = 0
    skipped: int = 0
    total: int = 0
    
    # Assertions
    assertions: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Logs
    logs: List[str] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Tags
    tags: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "test_login",
                "type": "unit",
                "status": "passed",
                "passed": 5,
                "total": 5,
                "created_by": "dev"
            }
        }
