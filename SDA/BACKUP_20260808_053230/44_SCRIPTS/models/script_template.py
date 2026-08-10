\"\"\"
SCRIPT TEMPLATE - Model template script
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class ScriptTemplate(BaseModel):
    \"\"\"Model template script\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str
    code: str
    description: Optional[str] = None
    
    # Template content
    content: str
    language: str
    
    # Template variables
    variables: List[Dict[str, Any]] = Field(default_factory=list)
    placeholders: List[str] = Field(default_factory=list)
    
    # Category
    category: str = Field(default="general", description="general, data, automation, report, integration")
    
    # Usage
    usage_count: int = 0
    last_used: Optional[datetime] = None
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Data Export Template",
                "code": "data_export_template",
                "language": "python",
                "content": "def main(params): return params",
                "category": "data",
                "created_by": "admin"
            }
        }
