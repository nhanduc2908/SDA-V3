\"\"\"
PIPELINE MODEL - Model pipeline
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Pipeline(BaseModel):
    \"\"\"Model pipeline\"\"\"
    
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    
    # Stages
    stages: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Triggers
    trigger: str = "manual"  # manual, push, schedule, webhook
    trigger_config: Dict[str, Any] = Field(default_factory=dict)
    
    # Status
    status: str = "idle"  # idle, running, success, failed
    last_run: Optional[datetime] = None
    last_result: Optional[Dict] = None
    
    # Notifications
    notify_on_success: bool = True
    notify_on_failure: bool = True
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Deploy Pipeline",
                "description": "Pipeline for deploying SDA system",
                "trigger": "push",
                "stages": [
                    {"name": "Build", "script": "build.sh"},
                    {"name": "Test", "script": "test.sh"},
                    {"name": "Deploy", "script": "deploy.sh"}
                ],
                "created_by": "admin"
            }
        }
