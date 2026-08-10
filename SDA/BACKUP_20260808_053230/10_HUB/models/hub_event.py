\"\"\"
HUB EVENT - Model event hub
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class HubEvent(BaseModel):
    \"\"\"Model event\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    
    # Event info
    name: str
    type: str = Field(..., description="system, business, error, audit")
    source: str  # System code
    
    # Content
    payload: Dict[str, Any] = Field(default_factory=dict)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    # Status
    status: str = Field(default="pending", description="pending, processing, processed, failed")
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.now)
    processed_at: Optional[datetime] = None
    
    # Error
    error: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "report_generated",
                "type": "business",
                "source": "RMS",
                "payload": {"report_id": "123", "status": "completed"}
            }
        }
