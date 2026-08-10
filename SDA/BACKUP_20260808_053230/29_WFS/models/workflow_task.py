\"\"\"
WORKFLOW TASK - Cong viec trong quy trinh
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class WorkflowTask(BaseModel):
    \"\"\"Task trong workflow\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    workflow_instance_id: str
    step_id: str
    step_name: str
    
    # Task info
    title: str
    description: Optional[str] = None
    priority: str = Field(default="medium", description="low, medium, high, urgent")
    
    # Status
    status: str = Field(default="pending", description="pending, in_progress, completed, rejected, skipped")
    
    # Assignees
    assignee: Optional[str] = None
    assignee_role: Optional[str] = None
    assigned_at: Optional[datetime] = None
    
    # Actions
    actions: List[Dict[str, Any]] = Field(default_factory=list)
    action_taken: Optional[str] = None
    comment: Optional[str] = None
    
    # Deadlines
    deadline: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    time_spent: int = 0  # seconds
    
    # Attachments
    attachments: List[str] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "workflow_instance_id": "wi123",
                "step_id": "step2",
                "step_name": "Review",
                "title": "Review Report",
                "assignee": "user1",
                "priority": "high"
            }
        }
