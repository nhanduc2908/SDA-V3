\"\"\"
QUEUE STATISTICS - Thong ke hang doi
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class QueueStatistics(BaseModel):
    \"\"\"Thống kê queue\"\"\"
    
    queue_name: str
    
    # Counts
    total_messages: int = 0
    pending: int = 0
    processing: int = 0
    completed: int = 0
    failed: int = 0
    retry: int = 0
    dead_letter: int = 0
    
    # Time metrics
    avg_wait_time: float = 0  # seconds
    avg_process_time: float = 0  # seconds
    avg_total_time: float = 0  # seconds
    max_wait_time: float = 0
    max_process_time: float = 0
    
    # Throughput
    messages_per_second: float = 0
    messages_per_minute: float = 0
    messages_per_hour: float = 0
    
    # Workers
    active_workers: int = 0
    total_workers: int = 0
    worker_utilization: float = 0  # percentage
    
    # Error rates
    error_rate: float = 0  # percentage
    retry_rate: float = 0  # percentage
    
    # Timestamp
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "queue_name": "report_generation",
                "total_messages": 1000,
                "pending": 50,
                "processing": 10,
                "completed": 900,
                "failed": 40,
                "avg_process_time": 5.2
            }
        }
