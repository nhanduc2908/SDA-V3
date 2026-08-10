\"\"\"
HUB ROUTE - Model route hub
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class HubRoute(BaseModel):
    \"\"\"Model route\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    
    # Route definition
    source: str  # System code
    target: str  # System code
    action: str
    path: str
    
    # Methods
    methods: List[str] = Field(default_factory=lambda: ["GET"])
    
    # Mapping
    mapping: Dict[str, str] = Field(default_factory=dict)
    transformation: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Middleware
    middlewares: List[str] = Field(default_factory=list)
    
    # Rate limit
    rate_limit: Optional[int] = Field(None, description="Requests per minute")
    timeout: int = Field(default=30, ge=1, le=300)
    
    # Status
    is_active: bool = True
    is_public: bool = False
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Statistics
    request_count: int = 0
    success_count: int = 0
    error_count: int = 0
    avg_response_time: float = 0.0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Export to RMS",
                "source": "EXIM",
                "target": "RMS",
                "action": "export_data",
                "path": "/api/export",
                "methods": ["POST"],
                "created_by": "admin"
            }
        }
