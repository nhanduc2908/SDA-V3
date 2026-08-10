\"\"\"
QUEUE MESSAGE - Tin nhan hang doi
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid
import json


class QueueMessage(BaseModel):
    \"\"\"Message trong queue\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    queue_name: str
    queue_type: str = Field(default="default", description="default, priority, delayed, dead_letter")
    
    # Message content
    payload: Dict[str, Any] = Field(..., description="Nội dung message")
    headers: Dict[str, Any] = Field(default_factory=dict)
    
    # Status
    status: str = Field(default="pending", description="pending, processing, completed, failed, retry, dead_letter")
    priority: int = Field(default=5, ge=0, le=10, description="0=lowest, 10=highest")
    
    # Timing
    created_at: datetime = Field(default_factory=datetime.now)
    scheduled_at: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None
    
    # Retry
    retry_count: int = 0
    max_retries: int = 3
    retry_delay: int = 60  # seconds
    last_error: Optional[str] = None
    
    # Delivery
    delivery_count: int = 0
    first_delivery_at: Optional[datetime] = None
    last_delivery_at: Optional[datetime] = None
    
    # Processing
    worker_id: Optional[str] = None
    process_duration: float = 0  # seconds
    
    # Result
    result: Optional[Any] = None
    error_details: Optional[Dict[str, Any]] = None
    
    # Metadata
    created_by: str = Field(default="system")
    tags: List[str] = Field(default_factory=list)
    correlation_id: Optional[str] = None
    message_group: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "queue_name": "report_generation",
                "payload": {"report_id": "rpt123", "format": "pdf"},
                "priority": 8,
                "created_by": "user1"
            }
        }
