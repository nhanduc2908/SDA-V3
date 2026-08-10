\"\"\"
DATA MAPPING - Model mapping du lieu
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class DataMapping(BaseModel):
    \"\"\"Model mapping dữ liệu\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    
    # Source
    source_field: str
    source_type: str = Field(..., description="string, number, date, boolean, object, array")
    
    # Target
    target_field: str
    target_type: str = Field(..., description="string, number, date, boolean, object, array")
    
    # Transformation
    transformation: Optional[str] = None
    transformation_params: Dict[str, Any] = Field(default_factory=dict)
    
    # Validation
    required: bool = False
    validation_rules: List[str] = Field(default_factory=list)
    default_value: Optional[Any] = None
    
    # Options
    options: Dict[str, Any] = Field(default_factory=dict)
    is_active: bool = True
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Customer Name Mapping",
                "source_field": "full_name",
                "source_type": "string",
                "target_field": "customer_name",
                "target_type": "string",
                "required": True,
                "created_by": "admin"
            }
        }
