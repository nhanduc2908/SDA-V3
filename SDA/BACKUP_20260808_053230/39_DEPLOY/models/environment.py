\"\"\"
ENVIRONMENT MODEL - Model moi truong
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Environment(BaseModel):
    \"\"\"Model môi trường\"\"\"
    
    id: Optional[str] = None
    name: str
    type: str  # development, staging, production
    description: Optional[str] = None
    
    # Configuration
    config: Dict[str, Any] = Field(default_factory=dict)
    variables: Dict[str, str] = Field(default_factory=dict)
    
    # Hosts
    hosts: List[str] = Field(default_factory=list)
    
    # Status
    status: str = "active"  # active, inactive, maintenance
    
    # Deployment
    current_version: Optional[str] = None
    last_deployment: Optional[datetime] = None
    deployment_count: int = 0
    
    # Health
    health_status: str = "unknown"  # healthy, degraded, unhealthy
    last_health_check: Optional[datetime] = None
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "production",
                "type": "production",
                "hosts": ["server1.sda.com", "server2.sda.com"],
                "status": "active",
                "created_by": "admin"
            }
        }
