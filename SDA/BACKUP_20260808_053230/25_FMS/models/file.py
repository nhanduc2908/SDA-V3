\"\"\"
FILE MODEL - Model file
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class File(BaseModel):
    \"\"\"Model file\"\"\"
    
    id: Optional[str] = None
    name: str
    path: str
    size: int = 0
    
    # File information
    extension: str
    mime_type: str
    file_type: str  # document, image, video, audio, archive, etc.
    
    # Metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)
    tags: List[str] = Field(default_factory=list)
    
    # Status
    status: str = "active"  # active, archived, deleted
    is_public: bool = False
    is_shared: bool = False
    
    # Ownership
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    accessed_at: Optional[datetime] = None
    
    # Security
    permissions: Dict[str, List[str]] = Field(default_factory=dict)
    is_encrypted: bool = False
    checksum: Optional[str] = None
    
    # Storage
    storage_type: str = "local"  # local, s3, cloud, ftp
    storage_path: Optional[str] = None
    backup_path: Optional[str] = None
    
    # Statistics
    download_count: int = 0
    view_count: int = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "document.pdf",
                "path": "/documents/document.pdf",
                "size": 1024000,
                "extension": "pdf",
                "created_by": "admin",
                "storage_type": "local"
            }
        }
