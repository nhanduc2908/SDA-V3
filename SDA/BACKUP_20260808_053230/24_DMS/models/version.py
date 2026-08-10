\"\"\"
VERSION MODEL - Model phien ban
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class Version(BaseModel):
    \"\"\"Model phiên bản\"\"\"
    
    id: Optional[str] = None
    document_id: str
    version: str
    
    # Content
    filename: str
    file_size: int
    file_type: str
    
    # Metadata
    changes: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    # Author
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Status
    is_current: bool = False
    is_published: bool = False
    
    class Config:
        json_schema_extra = {
            "example": {
                "document_id": "doc_001",
                "version": "2.0",
                "changes": "Updated content",
                "created_by": "editor",
                "is_current": True
            }
        }
