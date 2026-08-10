\"\"\"
GROUP MODEL - Model nhom nguoi dung
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class Group(BaseModel):
    \"\"\"Model nhóm\"\"\"
    
    id: Optional[int] = None
    name: str = Field(..., min_length=3, max_length=50)
    display_name: str
    description: Optional[str] = None
    
    # Members
    members: List[str] = Field(default_factory=list)  # User IDs
    roles: List[str] = Field(default_factory=list)    # Role names
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    created_by: Optional[str] = None
    
    # Status
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "management",
                "display_name": "Management Team",
                "description": "Quản lý và giám sát",
                "members": ["user1", "user2"],
                "roles": ["admin", "manager"]
            }
        }
