\"\"\"
QUERY MODEL - Model truy van tim kiem
\"\"\"

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class Query(BaseModel):
    \"\"\"Model truy vấn tìm kiếm\"\"\"
    
    text: str
    filters: Dict[str, Any] = Field(default_factory=dict)
    sort_by: Optional[str] = None
    sort_order: str = "desc"
    limit: int = 10
    offset: int = 0
    
    # Advanced options
    fields: List[str] = Field(default_factory=list)  # Fields to search
    highlight: bool = False
    fuzzy: bool = False
    fuzzy_distance: int = 1
    synonyms: bool = True
    
    # Facets
    facets: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "SDA analytics document",
                "filters": {"type": "document", "category": "technical"},
                "limit": 10,
                "highlight": True,
                "fuzzy": True
            }
        }
