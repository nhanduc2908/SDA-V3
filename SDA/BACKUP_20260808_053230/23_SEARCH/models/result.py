\"\"\"
RESULT MODEL - Model ket qua tim kiem
\"\"\"

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class SearchResult(BaseModel):
    \"\"\"Model kết quả tìm kiếm\"\"\"
    
    id: str
    title: str
    content: Optional[str] = None
    summary: Optional[str] = None
    
    # Score
    score: float = 0.0
    
    # Highlights
    highlights: Dict[str, List[str]] = Field(default_factory=dict)
    
    # Metadata
    source: Optional[str] = None
    type: Optional[str] = None
    category: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    
    # Additional data
    data: Dict[str, Any] = Field(default_factory=dict)
    created_at: Optional[str] = None


class SearchResponse(BaseModel):
    \"\"\"Model response tìm kiếm\"\"\"
    
    query: str
    total: int
    results: List[SearchResult]
    
    # Facets
    facets: Dict[str, Dict[str, int]] = Field(default_factory=dict)
    
    # Stats
    took_ms: int = 0
    suggestions: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "query": "SDA analytics",
                "total": 42,
                "results": [],
                "took_ms": 15
            }
        }
