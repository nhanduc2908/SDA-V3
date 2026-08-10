\"\"\"
TEST SUITE MODEL - Model bo test
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class TestSuite(BaseModel):
    \"\"\"Model bộ test\"\"\"
    
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    category: str  # unit, integration, e2e, performance, security
    
    # Tests
    tests: List[str] = Field(default_factory=list)  # Test IDs
    
    # Status
    status: str = "pending"
    
    # Results
    passed: int = 0
    failed: int = 0
    skipped: int = 0
    total: int = 0
    
    # Duration
    duration: float = 0.0
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Metadata
    created_by: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "API Test Suite",
                "category": "api",
                "tests": ["test_api_1", "test_api_2"],
                "created_by": "dev"
            }
        }
