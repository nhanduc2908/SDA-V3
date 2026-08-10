\"\"\"
POLICY MODEL - Model chinh sach
\"\"\"

from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class Policy(BaseModel):
    \"\"\"Model chính sách\"\"\"
    
    id: Optional[int] = None
    name: str = Field(..., min_length=3, max_length=50)
    description: Optional[str] = None
    version: str = "1.0"
    
    # Policy rules
    rules: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Effect: allow, deny
    effect: str = "allow"
    
    # Priority (higher = more priority)
    priority: int = 0
    
    # Status
    is_active: bool = True
    is_system: bool = False
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    created_by: Optional[str] = None
    
    # Conditions
    conditions: Dict[str, Any] = Field(default_factory=dict)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "admin_policy",
                "description": "Chính sách cho admin",
                "effect": "allow",
                "rules": [
                    {"resource": "*", "action": "*"}
                ]
            }
        }
