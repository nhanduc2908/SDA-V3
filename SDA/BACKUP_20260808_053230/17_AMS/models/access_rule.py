\"\"\"
ACCESS RULE MODEL - Model quy tac truy cap
\"\"\"

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class AccessRule(BaseModel):
    \"\"\"Model quy tắc truy cập\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    
    # Who
    roles: List[str] = Field(default_factory=list)  # Role names
    users: List[str] = Field(default_factory=list)  # User names
    groups: List[str] = Field(default_factory=list)  # Group names
    
    # What
    resources: List[str] = Field(default_factory=list)  # Resource names
    actions: List[str] = Field(default_factory=list)  # Action names
    
    # Effect
    effect: str = "allow"  # allow or deny
    
    # Conditions
    conditions: Dict[str, Any] = Field(default_factory=dict)
    
    # Priority
    priority: int = 0
    
    # Status
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "admin_access",
                "roles": ["admin"],
                "resources": ["*"],
                "actions": ["*"],
                "effect": "allow"
            }
        }
