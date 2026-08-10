\"\"\"
IMPORT FORMAT - Định dạng nhập
\"\"\"

from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
import uuid


class ImportFormat(BaseModel):
    \"\"\"Model định dạng nhập\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    format_type: str = Field(..., description=\"csv, excel, json, xml, txt\")
    description: Optional[str] = None
    
    # Format settings
    delimiter: str = Field(default=\",\")
    encoding: str = Field(default=\"utf-8\")
    has_header: bool = True
    date_format: str = Field(default=\"%Y-%m-%d %H:%M:%S\")
    number_format: str = Field(default=\"{:,.2f}\")
    null_value: str = Field(default=\"\")
    
    # Column mapping
    column_mapping: Dict[str, str] = Field(default_factory=dict)
    required_columns: List[str] = Field(default_factory=list)
    optional_columns: List[str] = Field(default_factory=list)
    
    # Validation
    validation_rules: List[Dict[str, Any]] = Field(default_factory=list)
    skip_invalid: bool = False
    max_errors: int = Field(default=100, ge=1)
    
    # Duplicate handling
    duplicate_handling: str = Field(default=\"skip\", description=\"skip, update, error\")
    duplicate_columns: List[str] = Field(default_factory=list)
    duplicate_key: Optional[str] = None
    
    # Batch processing
    batch_size: int = Field(default=1000, ge=1, le=10000)
    commit_interval: int = Field(default=1000, ge=1)
    
    # Excel specific
    sheet_name: Optional[str] = None
    start_row: int = Field(default=1, ge=1)
    
    # JSON specific
    json_path: Optional[str] = None
    
    # XML specific
    xpath: Optional[str] = None
    
    # Post-import actions
    post_actions: List[Dict[str, Any]] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Customer Import CSV",
                "format_type": "csv",
                "required_columns": ["id", "name", "email"],
                "duplicate_handling": "update",
                "duplicate_key": "id"
            }
        }
