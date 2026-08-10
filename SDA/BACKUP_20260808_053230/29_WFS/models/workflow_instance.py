\"\"\"
WORKFLOW INSTANCE - The hien quy trinh
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class WorkflowInstance(BaseModel):
    \"\"\"Instance của workflow\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    workflow_id: str
    workflow_name: str
    
    # Context
    context: Dict[str, Any] = Field(default_factory=dict)
    entity_id: Optional[str] = None  # ID của đối tượng liên quan
    entity_type: Optional[str] = None
    
    # Status
    status: str = Field(default="pending", description="pending, running, completed, rejected, cancelled")
    current_step: str = ""
    progress: int = 0
    
    # Steps
    steps: List[Dict] = Field(default_factory=list)
    completed_steps: List[str] = Field(default_factory=list)
    
    # Assignees
    assignee: Optional[str] = None
    assignee_role: Optional[str] = None
    
    # Deadlines
    deadline: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "workflow_id": "wf123",
                "workflow_name": "Report Approval",
                "status": "running",
                "current_step": "review",
                "created_by": "admin"
            }
        }
