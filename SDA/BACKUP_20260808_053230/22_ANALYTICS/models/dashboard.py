\"\"\"
DASHBOARD MODEL - Model Dashboard
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Dashboard(BaseModel):
    \"\"\"Model Dashboard\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    category: str  # executive, sales, marketing, product, operations
    
    # Configuration
    layout: List[Dict[str, Any]] = Field(default_factory=list)
    widgets: List[Dict[str, Any]] = Field(default_factory=list)
    filters: Dict[str, Any] = Field(default_factory=dict)
    
    # Data
    data: Dict[str, Any] = Field(default_factory=dict)
    last_updated: Optional[datetime] = None
    
    # Settings
    refresh_interval: int = 300  # seconds
    is_public: bool = False
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    created_by: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Executive Dashboard",
                "category": "executive",
                "refresh_interval": 300,
                "is_public": False
            }
        }
