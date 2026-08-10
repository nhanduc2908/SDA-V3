\"\"\"
WORKFLOW APPROVAL - Phe duyet
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class WorkflowApproval(BaseModel):
    \"\"\"Phê duyệt trong workflow\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    workflow_instance_id: str
    task_id: str
    
    # Approval info
    approver: str
    approver_role: Optional[str] = None
    decision: str = Field(..., description="approved, rejected, pending, skipped")
    comment: Optional[str] = None
    
    # Metadata
    approved_at: Optional[datetime] = None
    rejected_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Conditions
    conditions: List[Dict] = Field(default_factory=list)
    requirements: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "workflow_instance_id": "wi123",
                "task_id": "task123",
                "approver": "manager1",
                "decision": "approved",
                "comment": "Approved with minor changes"
            }
        }
