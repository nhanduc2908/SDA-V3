\"\"\"
LOG ENTRY - Model log entry
\"\"\"

from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field
from .log_level import LogLevel


class LogEntry(BaseModel):
    \"\"\"Model log entry\"\"\"
    
    id: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    level: LogLevel = LogLevel.INFO
    
    # Source
    source: str  # Tên nguồn (system, application, service, etc.)
    source_type: str  # Loại nguồn (system, app, db, api, etc.)
    host: Optional[str] = None
    
    # Content
    message: str
    category: Optional[str] = None
    component: Optional[str] = None
    
    # Context
    user_id: Optional[str] = None
    username: Optional[str] = None
    session_id: Optional[str] = None
    request_id: Optional[str] = None
    ip: Optional[str] = None
    
    # Data
    data: Dict[str, Any] = Field(default_factory=dict)
    tags: list = Field(default_factory=list)
    
    # Error
    exception: Optional[str] = None
    stack_trace: Optional[str] = None
    
    # Metadata
    environment: Optional[str] = None
    version: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "level": "INFO",
                "source": "api_gateway",
                "source_type": "api",
                "message": "User logged in successfully",
                "username": "admin",
                "ip": "192.168.1.100"
            }
        }
    
    def get_level_priority(self) -> int:
        \"\"\"Lấy độ ưu tiên của level\"\"\"
        return LogLevel.get_priority(self.level)
    
    def get_level_color(self) -> str:
        \"\"\"Lấy màu sắc\"\"\"
        return LogLevel.get_color(self.level)
