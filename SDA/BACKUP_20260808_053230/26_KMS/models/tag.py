\"\"\"
TAG MODEL - Model tag
\"\"\"

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field


class Tag(BaseModel):
    \"\"\"Model tag\"\"\"
    
    id: Optional[str] = None
    name: str
    slug: str
    description: Optional[str] = None
    
    # Statistics
    article_count: int = 0
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Settings
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Python",
                "slug": "python",
                "description": "Python programming articles",
                "created_by": "admin"
            }
        }
