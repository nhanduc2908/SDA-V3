\"\"\"
LOG SOURCE - Model nguon log
\"\"\"

from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class LogSource(BaseModel):
    \"\"\"Model nguồn log\"\"\"
    
    id: Optional[int] = None
    name: str
    type: str  # system, application, database, api, service, etc.
    description: Optional[str] = None
    
    # Connection
    host: Optional[str] = None
    port: Optional[int] = None
    protocol: Optional[str] = None
    
    # Collection
    is_active: bool = True
    collection_interval: int = 60  # seconds
    
    # Filtering
    include_levels: List[str] = Field(default_factory=list)
    exclude_patterns: List[str] = Field(default_factory=list)
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "api_gateway",
                "type": "api",
                "description": "API Gateway logs",
                "host": "localhost",
                "port": 8000,
                "is_active": True,
                "collection_interval": 30
            }
        }
