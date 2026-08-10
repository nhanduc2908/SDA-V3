\"\"\"
WORKFLOW DEFINITION - Dinh nghia quy trinh
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class WorkflowDefinition(BaseModel):
    \"\"\"Định nghĩa workflow\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    version: int = 1
    
    # Workflow info
    category: str = Field(..., description="approval, review, process, custom")
    status: str = Field(default="draft", description="draft, active, inactive, archived")
    is_active: bool = True
    
    # Steps
    steps: List[Dict[str, Any]] = Field(default_factory=list)
    transitions: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Conditions
    conditions: List[Dict[str, Any]] = Field(default_factory=list)
    triggers: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Assignees
    assignees: List[str] = Field(default_factory=list)
    roles: List[str] = Field(default_factory=list)
    
    # Deadlines
    deadline: Optional[int] = None  # hours
    escalation: Optional[Dict] = None
    
    # Notifications
    notifications: List[Dict] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    usage_count: int = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Report Approval Workflow",
                "description": "Approval workflow for reports",
                "category": "approval",
                "steps": [
                    {"id": "step1", "name": "Submit", "action": "submit"},
                    {"id": "step2", "name": "Review", "action": "review"},
                    {"id": "step3", "name": "Approve", "action": "approve"}
                ],
                "created_by": "admin"
            }
        }
