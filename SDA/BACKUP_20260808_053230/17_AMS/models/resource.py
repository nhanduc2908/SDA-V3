\"\"\"
RESOURCE MODEL - Model tai nguyen
\"\"\"

from typing import Optional, List
from pydantic import BaseModel, Field


class Resource(BaseModel):
    \"\"\"Model tài nguyên\"\"\"
    
    id: Optional[int] = None
    name: str = Field(..., min_length=2, max_length=50)
    display_name: str
    description: Optional[str] = None
    
    # Resource type
    resource_type: str  # user, document, project, system, api, etc.
    
    # Parent resource (for hierarchical)
    parent: Optional[str] = None
    
    # Actions allowed on this resource
    allowed_actions: List[str] = Field(default_factory=list)
    
    # Metadata
    is_active: bool = True
    is_protected: bool = False
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "user",
                "display_name": "Người dùng",
                "resource_type": "system",
                "allowed_actions": ["read", "write", "delete", "manage"]
            }
        }
