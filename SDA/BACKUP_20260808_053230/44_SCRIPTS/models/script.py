\"\"\"
SCRIPT - Model script
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class Script(BaseModel):
    \"\"\"Model script\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = Field(None, max_length=500)
    version: str = Field(default="1.0.0")
    
    # Script content
    content: str
    language: str = Field(..., description="python, javascript, bash, sql, groovy, powershell")
    
    # Script type
    script_type: str = Field(default="function", description="function, class, module, workflow, job")
    
    # Parameters
    parameters: List[Dict[str, Any]] = Field(default_factory=list)
    returns: Optional[Dict[str, Any]] = None
    
    # Dependencies
    dependencies: List[str] = Field(default_factory=list)
    imports: List[str] = Field(default_factory=list)
    
    # Configuration
    config: Dict[str, Any] = Field(default_factory=dict)
    environment: Dict[str, str] = Field(default_factory=dict)
    
    # Status
    status: str = Field(default="draft", description="draft, active, deprecated, archived")
    is_active: bool = True
    
    # Execution
    timeout: int = Field(default=300, ge=1, le=3600)
    max_memory: int = Field(default=512, ge=64, le=4096)
    priority: int = Field(default=5, ge=1, le=10)
    retry_count: int = Field(default=0, ge=0, le=5)
    
    # Schedule
    is_scheduled: bool = False
    schedule: Optional[str] = None
    schedule_timezone: str = "Asia/Ho_Chi_Minh"
    
    # Notifications
    notify_on_success: bool = False
    notify_on_failure: bool = True
    notification_emails: List[str] = Field(default_factory=list)
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    last_executed: Optional[datetime] = None
    
    # Statistics
    execution_count: int = 0
    success_count: int = 0
    error_count: int = 0
    avg_duration: float = 0.0
    avg_memory: float = 0.0
    total_duration: float = 0.0
    
    @validator('language')
    def validate_language(cls, v):
        allowed = ['python', 'javascript', 'bash', 'sql', 'groovy', 'powershell']
        if v not in allowed:
            raise ValueError(f'Language must be one of: {\", \".join(allowed)}')
        return v
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['draft', 'active', 'deprecated', 'archived']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {\", \".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Data Export Script",
                "code": "data_export",
                "description": "Script xuất dữ liệu",
                "language": "python",
                "content": "def main(params): return 'Hello World'",
                "created_by": "admin"
            }
        }
