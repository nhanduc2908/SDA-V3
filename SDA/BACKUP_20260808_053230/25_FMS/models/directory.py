\"\"\"
DIRECTORY MODEL - Model thu muc
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class Directory(BaseModel):
    \"\"\"Model thư mục\"\"\"
    
    id: Optional[str] = None
    name: str
    path: str
    description: Optional[str] = None
    
    # Parent
    parent_id: Optional[str] = None
    
    # Children
    subdirectories: List[str] = Field(default_factory=list)
    files: List[str] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Statistics
    file_count: int = 0
    total_size: int = 0
    
    # Permissions
    permissions: Dict[str, List[str]] = Field(default_factory=dict)
    is_public: bool = False
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Documents",
                "path": "/Documents",
                "created_by": "admin",
                "file_count": 10,
                "total_size": 1024000
            }
        }
