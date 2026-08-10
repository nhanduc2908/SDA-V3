\"\"\"
TASK TEMPLATE - Mau cong viec
\"\"\"

from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class TaskTemplate(BaseModel):
    \"\"\"Template cho task\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    
    # Template content
    title_template: str
    description_template: Optional[str] = None
    
    # Default values
    default_category: str = "general"
    default_priority: str = "medium"
    default_status: str = "pending"
    
    # Default assignees
    default_assignee: Optional[str] = None
    default_assignee_role: Optional[str] = None
    
    # Default metadata
    default_estimated_hours: float = 0
    default_tags: List[str] = Field(default_factory=list)
    default_metadata: Dict[str, Any] = Field(default_factory=dict)
    
    # Subtasks template
    subtasks: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Recurring
    default_recurring: bool = False
    default_recurring_pattern: Optional[str] = None
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    usage_count: int = 0
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Monthly Report Task",
                "title_template": "Generate {month} Report",
                "description_template": "Generate and review {month} sales report",
                "default_category": "report",
                "default_priority": "high",
                "created_by": "admin"
            }
        }
