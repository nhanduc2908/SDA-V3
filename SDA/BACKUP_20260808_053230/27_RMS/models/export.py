\"\"\"
EXPORT MODEL - Model xuat bao cao
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class Export(BaseModel):
    \"\"\"Model xuất báo cáo\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    report_id: str
    report_name: str
    report_title: str
    
    # Export info
    format: str = Field(..., description="pdf, excel, csv, html, json")
    filename: str
    file_size: int = 0
    file_path: Optional[str] = None
    
    # Options
    options: Dict[str, Any] = Field(default_factory=dict)
    include_charts: bool = True
    include_summary: bool = True
    include_filters: bool = True
    
    # Content
    content: Optional[str] = None
    compressed: bool = False
    encryption: bool = False
    password: Optional[str] = None
    
    # Status
    status: str = Field(default="pending", description="pending, processing, completed, failed")
    error_message: Optional[str] = None
    progress: int = 0
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    
    # Statistics
    download_count: int = 0
    view_count: int = 0
    last_download: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "report_id": "abc123",
                "report_name": "Sales Report",
                "report_title": "Monthly Sales",
                "format": "pdf",
                "filename": "sales_report_202401.pdf",
                "created_by": "admin"
            }
        }
