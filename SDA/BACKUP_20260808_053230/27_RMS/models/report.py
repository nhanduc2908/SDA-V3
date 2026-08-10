\"\"\"
REPORT MODEL - Model bao cao
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class Report(BaseModel):
    \"\"\"Model báo cáo chính\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=500)
    category: str = Field(..., description="financial, sales, operational, analytics")
    
    # Configuration
    config: Dict[str, Any] = Field(default_factory=dict)
    filters: Dict[str, Any] = Field(default_factory=dict)
    columns: List[Dict[str, Any]] = Field(default_factory=list)
    groups: List[str] = Field(default_factory=list)
    sort_by: Optional[str] = None
    sort_order: str = "asc"
    limit: Optional[int] = None
    
    # Data
    data_source: str = Field(..., description="Nguon du lieu")
    query: Optional[str] = None
    data: List[Dict] = Field(default_factory=list)
    
    # Visualization
    charts: List[Dict[str, Any]] = Field(default_factory=list)
    chart_type: Optional[str] = "bar"
    
    # Template
    template_id: Optional[str] = None
    custom_template: Optional[str] = None
    
    # Status
    status: str = Field(default="draft", description="draft, generated, scheduled, archived")
    is_active: bool = True
    is_public: bool = False
    tags: List[str] = Field(default_factory=list)
    
    # Schedule
    is_scheduled: bool = False
    schedule: Optional[str] = None
    recipients: List[str] = Field(default_factory=list)
    email_subject: Optional[str] = None
    email_body: Optional[str] = None
    
    # Metadata
    created_by: str = Field(..., description="Nguoi tao")
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    generated_at: Optional[datetime] = None
    last_export: Optional[datetime] = None
    
    # Statistics
    view_count: int = 0
    download_count: int = 0
    export_count: int = 0
    share_count: int = 0
    
    # Version
    version: int = 1
    
    @validator('category')
    def validate_category(cls, v):
        allowed = ['financial', 'sales', 'operational', 'analytics', 'marketing', 'hr', 'custom']
        if v not in allowed:
            raise ValueError(f'Category must be one of: {", ".join(allowed)}')
        return v
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['draft', 'generated', 'scheduled', 'archived', 'deleted']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {", ".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Monthly Sales Report",
                "title": "Monthly Sales Performance Report",
                "category": "sales",
                "data_source": "sales_db",
                "created_by": "admin",
                "is_scheduled": True,
                "schedule": "0 9 1 * *"
            }
        }
