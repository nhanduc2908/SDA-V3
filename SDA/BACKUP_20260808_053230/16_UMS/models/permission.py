\"\"\"
PERMISSION MODEL - Model quyen
\"\"\"

from typing import Optional
from pydantic import BaseModel, Field


class Permission(BaseModel):
    \"\"\"Model quyền\"\"\"
    
    id: Optional[int] = None
    name: str
    resource: str
    action: str  # read, write, delete, execute, manage, *
    description: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "user_read",
                "resource": "user",
                "action": "read",
                "description": "Xem thông tin người dùng"
            }
        }
    
    @property
    def permission_string(self) -> str:
        \"\"\"Tạo chuỗi quyền\"\"\"
        return f"{self.action}:{self.resource}"
