\"\"\"
REPORT MODEL - Model bao cao
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Report(BaseModel):
    \"\"\"Model Báo cáo\"\"\"
    
    id: Optional[int] = None
    name: str
    title: str
    description: Optional[str] = None
    type: str  # daily, weekly, monthly, quarterly, custom
    
    # Content
    sections: List[Dict[str, Any]] = Field(default_factory=list)
    charts: List[Dict[str, Any]] = Field(default_factory=list)
    tables: List[Dict[str, Any]] = Field(default_factory=list)
    insights: List[str] = Field(default_factory=list)
    
    # Data
    data: Dict[str, Any] = Field(default_factory=dict)
    generated_at: Optional[datetime] = None
    date_range: Dict[str, str] = Field(default_factory=dict)
    
    # Delivery
    recipients: List[str] = Field(default_factory=list)
    delivery_method: str = "email"  # email, download, api
    is_scheduled: bool = False
    schedule: Optional[str] = None  # cron expression
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    created_by: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Weekly_Sales_Report",
                "title": "Weekly Sales Performance Report",
                "type": "weekly",
                "delivery_method": "email",
                "is_scheduled": True,
                "schedule": "0 9 * * 1"
            }
        }
