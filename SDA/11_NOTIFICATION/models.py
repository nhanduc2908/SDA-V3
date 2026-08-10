\"\"\"
11_NOTIFICATION - Data Models
\"\"\"

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List, Dict, Any
from enum import Enum

# Enums
class Status(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    PENDING = "pending"
    DELETED = "deleted"

class Priority(Enum):
    LOW = 0
    NORMAL = 1
    HIGH = 2
    CRITICAL = 3

# Base model
@dataclass
class BaseModel:
    id: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    status: Status = Status.ACTIVE
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "status": self.status.value
        }

# TODO: Define models for 11_NOTIFICATION
# Example:
# @dataclass
# class ExampleModel(BaseModel):
#     name: str
#     description: Optional[str] = None
#     metadata: Dict[str, Any] = field(default_factory=dict)
