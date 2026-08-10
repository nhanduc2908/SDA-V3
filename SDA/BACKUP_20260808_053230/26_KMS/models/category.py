\"\"\"
CATEGORY MODEL - Model danh muc
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class Category(BaseModel):
    \"\"\"Model danh mục\"\"\"
    
    id: Optional[str] = None
    name: str
    slug: str
    description: Optional[str] = None
    
    # Hierarchy
    parent_id: Optional[str] = None
    children: List[str] = Field(default_factory=list)
    
    # Statistics
    article_count: int = 0
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Settings
    is_active: bool = True
    is_public: bool = True
    icon: Optional[str] = None
    color: Optional[str] = None
    
    # Order
    order: int = 0
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Getting Started",
                "slug": "getting-started",
                "description": "Articles for new users",
                "created_by": "admin",
                "is_public": True,
                "order": 1
            }
        }
