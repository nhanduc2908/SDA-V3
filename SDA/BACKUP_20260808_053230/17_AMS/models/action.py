\"\"\"
ACTION MODEL - Model hanh dong
\"\"\"

from typing import Optional
from pydantic import BaseModel, Field


class Action(BaseModel):
    \"\"\"Model hành động\"\"\"
    
    id: Optional[int] = None
    name: str = Field(..., min_length=2, max_length=30)
    display_name: str
    description: Optional[str] = None
    
    # Action type
    action_type: str  # read, write, delete, execute, manage, publish, review
    
    # Required permissions
    required_permissions: List[str] = Field(default_factory=list)
    
    # Is destructive action
    is_destructive: bool = False
    
    # Requires approval
    requires_approval: bool = False
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "user_delete",
                "display_name": "Xóa người dùng",
                "action_type": "delete",
                "is_destructive": True,
                "requires_approval": True
            }
        }
