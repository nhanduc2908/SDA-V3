\"\"\"
USER MODEL - Model nguoi dung
\"\"\"

from datetime import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel, EmailStr, Field


class User(BaseModel):
    \"\"\"Model người dùng\"\"\"
    
    id: Optional[int] = None
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password_hash: str
    full_name: Optional[str] = None
    avatar: Optional[str] = None
    
    # Roles
    roles: List[str] = Field(default_factory=list)
    groups: List[str] = Field(default_factory=list)
    
    # Status
    is_active: bool = True
    is_verified: bool = False
    is_locked: bool = False
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    last_login: Optional[datetime] = None
    last_ip: Optional[str] = None
    
    # Preferences
    preferences: Dict[str, any] = Field(default_factory=dict)
    language: str = "vi"
    timezone: str = "Asia/Ho_Chi_Minh"
    
    # Security
    mfa_enabled: bool = False
    mfa_secret: Optional[str] = None
    failed_attempts: int = 0
    locked_until: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "sda_user",
                "email": "user@sda.com",
                "full_name": "SDA User",
                "roles": ["viewer"],
                "groups": ["default"]
            }
        }
