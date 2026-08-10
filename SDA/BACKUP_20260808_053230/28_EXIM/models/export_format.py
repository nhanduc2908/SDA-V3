\"\"\"
EXPORT FORMAT - Định dạng xuất
\"\"\"

from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
import uuid


class ExportFormat(BaseModel):
    \"\"\"Model định dạng xuất\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    format_type: str = Field(..., description=\"csv, excel, json, xml, pdf, html, txt\")
    description: Optional[str] = None
    
    # Format settings
    delimiter: str = Field(default=\",\")
    encoding: str = Field(default=\"utf-8\")
    include_header: bool = True
    date_format: str = Field(default=\"%Y-%m-%d %H:%M:%S\")
    number_format: str = Field(default=\"{:,.2f}\")
    null_value: str = Field(default=\"\")
    
    # Columns
    columns: List[Dict[str, Any]] = Field(default_factory=list)
    column_mapping: Dict[str, str] = Field(default_factory=dict)
    hidden_columns: List[str] = Field(default_factory=list)
    
    # Excel specific
    sheet_name: Optional[str] = None
    auto_width: bool = True
    freeze_panes: Optional[str] = None
    
    # JSON specific
    json_indent: int = Field(default=2, ge=0, le=10)
    json_ensure_ascii: bool = False
    
    # XML specific
    root_tag: str = Field(default=\"data\")
    row_tag: str = Field(default=\"record\")
    attributes: Dict[str, str] = Field(default_factory=dict)
    
    # CSV specific
    quote_char: str = Field(default='\"')
    escape_char: str = Field(default='\\\\')
    
    # PDF specific
    page_size: str = Field(default=\"A4\")
    orientation: str = Field(default=\"portrait\")
    
    # Compression
    compression: str = Field(default=\"none\", description=\"none, gzip, zip\")
    
    # Template
    template_id: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Customer Export CSV",
                "format_type": "csv",
                "delimiter": ",",
                "columns": [
                    {"field": "id", "label": "ID", "width": 10},
                    {"field": "name", "label": "Name", "width": 30}
                ]
            }
        }
