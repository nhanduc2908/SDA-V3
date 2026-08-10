\"\"\"
DOCUMENT MODEL - Model tai lieu
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Document(BaseModel):
    \"\"\"Model tài liệu\"\"\"
    
    id: Optional[str] = None
    name: str
    title: str
    description: Optional[str] = None
    
    # File information
    filename: str
    file_size: int = 0
    file_type: str  # pdf, docx, xlsx, txt, image, etc.
    mime_type: str
    extension: str
    
    # Content
    content: Optional[str] = None
    content_type: str = "text"  # text, binary, image, etc.
    
    # Metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)
    tags: List[str] = Field(default_factory=list)
    categories: List[str] = Field(default_factory=list)
    
    # Version
    version: str = "1.0"
    version_history: List[Dict] = Field(default_factory=list)
    
    # Status
    status: str = "draft"  # draft, published, archived, deleted
    is_public: bool = False
    is_active: bool = True
    
    # Ownership
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    owned_by: Optional[str] = None
    folder_id: Optional[str] = None
    
    # Security
    permissions: Dict[str, List[str]] = Field(default_factory=dict)
    encryption: bool = False
    
    # Additional
    thumbnail: Optional[str] = None
    preview_url: Optional[str] = None
    download_count: int = 0
    view_count: int = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "SDA_User_Manual",
                "title": "SDA System User Manual",
                "filename": "sda_user_manual.pdf",
                "file_type": "pdf",
                "created_by": "admin",
                "status": "published"
            }
        }
