\"\"\"
TASK HISTORY - Lich su cong viec
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class TaskHistory(BaseModel):
    \"\"\"Lịch sử task\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    task_id: str
    
    # Event
    event_type: str = Field(..., description="created, updated, assigned, status_changed, completed, commented")
    event_description: str
    
    # Changes
    changes: Dict[str, Any] = Field(default_factory=dict)
    old_value: Optional[Any] = None
    new_value: Optional[Any] = None
    
    # Actor
    actor: str
    actor_role: Optional[str] = None
    
    # Timestamp
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "task_id": "task123",
                "event_type": "status_changed",
                "event_description": "Task status changed from pending to in_progress",
                "old_value": "pending",
                "new_value": "in_progress",
                "actor": "user1"
            }
        }
