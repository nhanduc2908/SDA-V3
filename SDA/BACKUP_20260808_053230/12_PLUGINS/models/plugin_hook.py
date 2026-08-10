\"\"\"
PLUGIN HOOK - Model hook plugin
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class PluginHook(BaseModel):
    \"\"\"Model hook plugin\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str
    plugin_id: str
    plugin_code: str
    
    # Hook info
    hook_type: str = Field(..., description=\"filter, action, event\")
    priority: int = Field(default=10, ge=0, le=100)
    
    # Callback
    callback: str  # Function name or path
    args: List[Any] = Field(default_factory=list)
    kwargs: Dict[str, Any] = Field(default_factory=dict)
    
    # Status
    is_active: bool = True
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "export_data",
                "plugin_id": "plg123",
                "plugin_code": "export_plugin",
                "hook_type": "filter",
                "priority": 10
            }
        }
