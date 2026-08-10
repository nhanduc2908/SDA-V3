\"\"\"
KPI MODEL - Model KPI
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class KPI(BaseModel):
    \"\"\"Model KPI\"\"\"
    
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    category: str  # financial, operational, customer, growth, etc.
    
    # Value
    current_value: float = 0.0
    target_value: float = 0.0
    previous_value: float = 0.0
    
    # Trend
    trend: str = "stable"  # up, down, stable
    change_percent: float = 0.0
    
    # Status
    status: str = "on_track"  # on_track, warning, critical, exceeded
    
    # Unit
    unit: str = "%"
    format: str = "number"  # number, percentage, currency, time
    
    # Metadata
    updated_at: datetime = Field(default_factory=datetime.now)
    created_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Revenue Growth",
                "category": "financial",
                "current_value": 25.5,
                "target_value": 30.0,
                "unit": "%",
                "status": "on_track"
            }
        }
