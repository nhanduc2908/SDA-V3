\"\"\"
TASK MODEL - Model cong viec
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class Task(BaseModel):
    \"\"\"Model công việc\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    
    # Task info
    category: str = Field(default="general", description="general, project, report, approval, custom")
    priority: str = Field(default="medium", description="low, medium, high, urgent, critical")
    status: str = Field(default="pending", description="pending, in_progress, review, completed, cancelled, blocked")
    
    # Assignment
    assignee: Optional[str] = None
    assignee_role: Optional[str] = None
    assignee_group: Optional[str] = None
    created_by: str
    
    # Dates
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Time tracking
    estimated_hours: float = 0
    actual_hours: float = 0
    time_spent: int = 0  # seconds
    
    # Progress
    progress: int = Field(default=0, ge=0, le=100)
    
    # Relationships
    parent_task_id: Optional[str] = None
    subtasks: List[str] = Field(default_factory=list)
    dependencies: List[str] = Field(default_factory=list)
    dependents: List[str] = Field(default_factory=list)
    
    # Tags
    tags: List[str] = Field(default_factory=list)
    
    # Additional data
    metadata: Dict[str, Any] = Field(default_factory=dict)
    attachments: List[str] = Field(default_factory=list)
    comments: List[str] = Field(default_factory=list)
    
    # Recurring
    is_recurring: bool = False
    recurring_pattern: Optional[str] = None  # daily, weekly, monthly
    
    # Reminders
    reminders: List[Dict] = Field(default_factory=list)
    
    # Linked entities
    linked_report_id: Optional[str] = None
    linked_workflow_id: Optional[str] = None
    
    @validator('priority')
    def validate_priority(cls, v):
        allowed = ['low', 'medium', 'high', 'urgent', 'critical']
        if v not in allowed:
            raise ValueError(f'Priority must be one of: {", ".join(allowed)}')
        return v
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['pending', 'in_progress', 'review', 'completed', 'cancelled', 'blocked']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {", ".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Complete Monthly Report",
                "description": "Generate and review monthly sales report",
                "category": "report",
                "priority": "high",
                "assignee": "user1",
                "created_by": "admin",
                "due_date": "2024-12-31T23:59:59",
                "estimated_hours": 4
            }
        }
