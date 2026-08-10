\"\"\"
DEPLOYMENT MODEL - Model trien khai
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Deployment(BaseModel):
    \"\"\"Model triển khai\"\"\"
    
    id: Optional[str] = None
    name: str
    version: str
    environment: str  # development, staging, production
    
    # Status
    status: str = "pending"  # pending, running, success, failed, rollback
    
    # Configuration
    config: Dict[str, Any] = Field(default_factory=dict)
    variables: Dict[str, str] = Field(default_factory=dict)
    
    # Artifacts
    artifacts: List[Dict] = Field(default_factory=list)
    
    # Timeline
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    duration: Optional[float] = None
    
    # Logs
    logs: List[Dict] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Rollback
    previous_version: Optional[str] = None
    rollback_available: bool = False
    
    # Notifications
    notify_on_success: bool = True
    notify_on_failure: bool = True
    recipients: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "SDA_v2.0.0_deploy",
                "version": "2.0.0",
                "environment": "production",
                "created_by": "admin",
                "status": "pending"
            }
        }
