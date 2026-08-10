\"\"\"
FOLDER MODEL - Model thu muc
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class Folder(BaseModel):
    \"\"\"Model thư mục\"\"\"
    
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    path: str
    
    # Parent
    parent_id: Optional[str] = None
    
    # Children
    children: List[str] = Field(default_factory=list)
    documents: List[str] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Permissions
    permissions: Dict[str, List[str]] = Field(default_factory=dict)
    is_public: bool = False
    
    # Statistics
    document_count: int = 0
    size: int = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Documents",
                "path": "/Documents",
                "created_by": "admin",
                "document_count": 10
            }
        }
