\"\"\"
AUDIT EVENT MODEL - Model su kien kiem tra
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class AuditEvent(BaseModel):
    \"\"\"Model sự kiện kiểm tra\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    
    # Event type
    event_type: str
    category: str
    
    # Severity
    severity: str = "medium"
    
    # Trigger
    trigger: Optional[str] = None
    
    # Actions
    required_actions: list = Field(default_factory=list)
    
    # Notification
    notify: bool = False
    notify_roles: list = Field(default_factory=list)
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "failed_login",
                "description": "Đăng nhập thất bại",
                "event_type": "login_failed",
                "category": "authentication",
                "severity": "high",
                "notify": True,
                "notify_roles": ["admin", "security"]
            }
        }
