\"\"\"
AUDIT RULE MODEL - Model quy tac kiem tra
\"\"\"

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class AuditRule(BaseModel):
    \"\"\"Model quy tắc kiểm tra\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    severity: str = "medium"
    
    # Condition
    condition_type: str  # event, time, user, resource, etc.
    condition: Dict[str, Any]
    
    # Actions
    actions: List[str] = Field(default_factory=list)  # log, notify, alert, block, etc.
    
    # Notification
    notify: bool = False
    notify_channels: List[str] = Field(default_factory=list)
    
    # Status
    is_active: bool = True
    is_system: bool = False
    
    # Metadata
    created_at: str
    updated_at: str
    created_by: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "multiple_failed_logins",
                "description": "Phát hiện nhiều lần đăng nhập thất bại",
                "severity": "high",
                "condition_type": "event",
                "condition": {
                    "event_type": "login_failed",
                    "count": 5,
                    "time_window": 300
                },
                "actions": ["log", "notify", "alert"],
                "notify": True
            }
        }
