\"\"\"
AUDIT LOG MODEL - Model log kiem tra
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class AuditLog(BaseModel):
    \"\"\"Model log kiểm tra\"\"\"
    
    id: Optional[int] = None
    event_id: str = Field(..., description="Mã sự kiện")
    
    # Event details
    event_type: str  # login, logout, create, update, delete, view, export, etc.
    event_category: str  # authentication, authorization, data, system, user, etc.
    event_severity: str  # low, medium, high, critical
    
    # User info
    user_id: Optional[str] = None
    username: Optional[str] = None
    user_role: Optional[str] = None
    user_ip: Optional[str] = None
    user_agent: Optional[str] = None
    
    # Resource info
    resource_type: Optional[str] = None
    resource_id: Optional[str] = None
    resource_name: Optional[str] = None
    
    # Action details
    action: str
    status: str  # success, failure, pending
    message: Optional[str] = None
    
    # Data
    old_data: Optional[Dict[str, Any]] = None
    new_data: Optional[Dict[str, Any]] = None
    changes: Optional[List[Dict[str, Any]]] = None
    
    # Metadata
    timestamp: datetime = Field(default_factory=datetime.now)
    duration: Optional[float] = None
    session_id: Optional[str] = None
    
    # Compliance
    compliance_required: bool = False
    compliance_status: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "event_type": "login",
                "event_category": "authentication",
                "event_severity": "medium",
                "username": "admin",
                "action": "login",
                "status": "success",
                "message": "User logged in successfully"
            }
        }
