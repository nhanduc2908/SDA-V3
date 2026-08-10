\"\"\"
QUEUE BATCH - Xu ly hang loat
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class QueueBatch(BaseModel):
    \"\"\"Xử lý batch trong queue\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str
    description: Optional[str] = None
    
    # Batch config
    message_ids: List[str] = Field(default_factory=list)
    queue_name: str
    
    # Status
    status: str = Field(default="pending", description="pending, processing, completed, failed")
    total_messages: int = 0
    processed_messages: int = 0
    success_count: int = 0
    error_count: int = 0
    
    # Timing
    created_at: datetime = Field(default_factory=datetime.now)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Metadata
    created_by: str
    parameters: Dict[str, Any] = Field(default_factory=dict)
    errors: List[Dict[str, Any]] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Batch Report Generation",
                "queue_name": "report_generation",
                "message_ids": ["msg1", "msg2", "msg3"],
                "created_by": "admin"
            }
        }
