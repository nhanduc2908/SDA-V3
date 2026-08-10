\"\"\"
PLUGIN - Model plugin
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class Plugin(BaseModel):
    \"\"\"Model plugin\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=1, max_length=50)
    version: str = Field(default="1.0.0")
    description: Optional[str] = Field(None, max_length=500)
    
    # Plugin info
    author: str
    author_email: Optional[str] = None
    website: Optional[str] = None
    license: str = Field(default="MIT")
    
    # Dependencies
    dependencies: List[str] = Field(default_factory=list)
    requires: List[str] = Field(default_factory=list)
    conflicts: List[str] = Field(default_factory=list)
    
    # Configuration
    config: Dict[str, Any] = Field(default_factory=dict)
    settings: Dict[str, Any] = Field(default_factory=dict)
    
    # Hooks
    hooks: List[str] = Field(default_factory=list)
    events: List[str] = Field(default_factory=list)
    filters: List[str] = Field(default_factory=list)
    actions: List[str] = Field(default_factory=list)
    
    # Status
    status: str = Field(default="inactive", description="inactive, active, error, disabled")
    is_active: bool = False
    is_installed: bool = False
    
    # Paths
    path: Optional[str] = None
    entry_point: Optional[str] = None
    
    # Metadata
    installed_at: Optional[datetime] = None
    activated_at: Optional[datetime] = None
    updated_at: datetime = Field(default_factory=datetime.now)
    created_by: str = Field(default="system")
    
    # Statistics
    usage_count: int = 0
    error_count: int = 0
    last_used: Optional[datetime] = None
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['inactive', 'active', 'error', 'disabled', 'uninstalled']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {\", \".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Export Plugin",
                "code": "export_plugin",
                "version": "1.0.0",
                "author": "SDA Team",
                "description": "Plugin xuất dữ liệu",
                "dependencies": ["exim>=1.0.0"]
            }
        }
