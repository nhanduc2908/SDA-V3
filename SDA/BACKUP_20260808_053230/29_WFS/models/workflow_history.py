\"\"\"
WORKFLOW HISTORY - Lich su quy trinh
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class WorkflowHistory(BaseModel):
    \"\"\"Lịch sử workflow\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    workflow_instance_id: str
    
    # Event
    event_type: str = Field(..., description="started, step_completed, approved, rejected, escalated, cancelled")
    step_id: Optional[str] = None
    step_name: Optional[str] = None
    
    # Action
    action: str
    actor: str
    actor_role: Optional[str] = None
    
    # Details
    details: Dict[str, Any] = Field(default_factory=dict)
    comment: Optional[str] = None
    
    # Timestamp
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "workflow_instance_id": "wi123",
                "event_type": "approved",
                "action": "approve",
                "actor": "manager1",
                "comment": "Approved"
            }
        }
