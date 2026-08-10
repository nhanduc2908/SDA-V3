\"\"\"
DATASET MODEL - Model tap du lieu
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Dataset(BaseModel):
    \"\"\"Model tập dữ liệu\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    
    # Schema
    schema_name: str
    table_name: str
    columns: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Statistics
    row_count: int = 0
    size_bytes: int = 0
    last_updated: Optional[datetime] = None
    
    # Data quality
    quality_score: float = 0.0
    completeness: float = 0.0
    accuracy: float = 0.0
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    
    # Source
    source_id: Optional[int] = None
    source_name: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "user_analytics",
                "schema_name": "analytics",
                "table_name": "user_metrics",
                "columns": [
                    {"name": "user_id", "type": "integer"},
                    {"name": "username", "type": "varchar"},
                    {"name": "activity_count", "type": "integer"}
                ]
            }
        }
