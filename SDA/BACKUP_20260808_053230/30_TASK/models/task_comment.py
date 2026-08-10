\"\"\"
TASK COMMENT - Binh luan cong viec
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class TaskComment(BaseModel):
    \"\"\"Bình luận trong task\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    task_id: str
    content: str = Field(..., min_length=1, max_length=1000)
    
    # Author
    author: str
    author_role: Optional[str] = None
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_edited: bool = False
    
    # Replies
    replies: List[str] = Field(default_factory=list)
    parent_comment_id: Optional[str] = None
    
    # Attachments
    attachments: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "task_id": "task123",
                "content": "Task is in progress, should be done by Friday",
                "author": "user1"
            }
        }
