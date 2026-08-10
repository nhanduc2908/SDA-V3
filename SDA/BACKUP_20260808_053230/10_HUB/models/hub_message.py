\"\"\"
HUB MESSAGE - Model tin nhắn hub
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class HubMessage(BaseModel):
    \"\"\"Model tin nhắn\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    
    # Message info
    type: str = Field(..., description="request, response, event, command, notification")
    action: str
    source: str  # System code
    target: str  # System code
    
    # Content
    payload: Dict[str, Any] = Field(default_factory=dict)
    headers: Dict[str, str] = Field(default_factory=dict)
    
    # Status
    status: str = Field(default="pending", description="pending, sent, delivered, processed, failed")
    priority: int = Field(default=1, ge=1, le=5)
    
    # Tracking
    correlation_id: Optional[str] = None
    reply_to: Optional[str] = None
    transaction_id: Optional[str] = None
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.now)
    sent_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None
    processed_at: Optional[datetime] = None
    
    # Error
    error: Optional[str] = None
    retry_count: int = 0
    max_retry: int = 3
    
    @validator('type')
    def validate_type(cls, v):
        allowed = ['request', 'response', 'event', 'command', 'notification']
        if v not in allowed:
            raise ValueError(f'Type must be one of: {", ".join(allowed)}')
        return v
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['pending', 'sent', 'delivered', 'processed', 'failed']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {", ".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "type": "request",
                "action": "get_report",
                "source": "EXIM",
                "target": "RMS",
                "payload": {"report_id": "123"}
            }
        }
