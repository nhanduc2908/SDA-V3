\"\"\"
DOCUMENT MODEL - Model tai lieu tim kiem
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Document(BaseModel):
    \"\"\"Model tài liệu cho tìm kiếm\"\"\"
    
    id: str
    title: str
    content: str
    summary: Optional[str] = None
    
    # Metadata
    type: str  # document, page, file, record, etc.
    source: str  # database, file, api, etc.
    category: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    indexed_at: Optional[datetime] = None
    
    # Additional fields
    fields: Dict[str, Any] = Field(default_factory=dict)
    
    # Search specific
    boost: float = 1.0
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "doc_001",
                "title": "SDA System Documentation",
                "content": "Smart Document Analytics System documentation...",
                "type": "document",
                "source": "dms",
                "tags": ["sda", "document", "analytics"],
                "category": "technical"
            }
        }
