\"\"\"
TASK DEPENDENCY - Phu thuoc cong viec
\"\"\"

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class TaskDependency(BaseModel):
    \"\"\"Phụ thuộc giữa các task\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    task_id: str
    depends_on_task_id: str
    
    # Dependency type
    dependency_type: str = Field(default="finish_to_start", 
                                 description="finish_to_start, start_to_start, finish_to_finish, start_to_finish")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    created_by: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "task_id": "task123",
                "depends_on_task_id": "task122",
                "dependency_type": "finish_to_start",
                "created_by": "admin"
            }
        }
