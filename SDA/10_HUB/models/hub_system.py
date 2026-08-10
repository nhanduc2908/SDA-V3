"""
HUB SYSTEM - Model hệ thống hub
"""

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
import uuid


class HubSystem(BaseModel):
    """Model hệ thống kết nối"""
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = Field(None, max_length=500)
    
    # System type
    system_type: str = Field(..., description="rms, wfs, exim, erp, crm, hrm, custom")
    version: str = Field(default="1.0.0")
    
    # Connection
    connection_type: str = Field(..., description="rest, soap, grpc, mqtt, websocket, file")
    endpoint: str
    port: Optional[int] = Field(None, ge=1, le=65535)
    
    # Authentication
    auth_type: str = Field(default="none", description="none, api_key, oauth2, basic, jwt")
    auth_config: Dict[str, Any] = Field(default_factory=dict)
    
    # Configuration
    config: Dict[str, Any] = Field(default_factory=dict)
    timeout: int = Field(default=30, ge=1, le=300)
    retry_count: int = Field(default=3, ge=0, le=10)
    
    # Status
    status: str = Field(default="active", description="active, inactive, error, maintenance")
    is_active: bool = True
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    last_check: Optional[datetime] = None
    last_error: Optional[str] = None
    
    # Statistics
    request_count: int = 0
    success_count: int = 0
    error_count: int = 0
    avg_response_time: float = 0.0
    
    @validator('system_type')
    def validate_system_type(cls, v):
        allowed = [
            'rms', 'wfs', 'exim', 'erp', 'crm', 'hrm', 'custom',
            # SDA system group types
            'core', 'interface', 'security', 'data', 'document',
            'workflow', 'monitoring', 'integration', 'admin', 'support',
            'hub',
        ]
        if v not in allowed:
            raise ValueError(f'System type must be one of: {", ".join(allowed)}')
        return v
    
    @validator('connection_type')
    def validate_connection_type(cls, v):
        allowed = ['rest', 'soap', 'grpc', 'mqtt', 'websocket', 'file']
        if v not in allowed:
            raise ValueError(f'Connection type must be one of: {", ".join(allowed)}')
        return v
    
    @validator('auth_type')
    def validate_auth_type(cls, v):
        allowed = ['none', 'api_key', 'oauth2', 'basic', 'jwt']
        if v not in allowed:
            raise ValueError(f'Auth type must be one of: {", ".join(allowed)}')
        return v
    
    @validator('status')
    def validate_status(cls, v):
        allowed = ['active', 'inactive', 'error', 'maintenance']
        if v not in allowed:
            raise ValueError(f'Status must be one of: {", ".join(allowed)}')
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "RMS System",
                "code": "RMS",
                "system_type": "rms",
                "connection_type": "rest",
                "endpoint": "http://localhost:8000",
                "auth_type": "api_key",
                "created_by": "admin"
            }
        }
