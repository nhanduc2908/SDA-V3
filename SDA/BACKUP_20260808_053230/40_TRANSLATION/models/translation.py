\"\"\"
TRANSLATION MODEL - Model dich thuật
\"\"\"

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field


class Translation(BaseModel):
    \"\"\"Model bản dịch\"\"\"
    
    id: Optional[str] = None
    key: str
    locale: str
    value: str
    
    # Context
    context: Optional[str] = None
    domain: str = "messages"  # messages, errors, ui, system
    
    # Status
    is_translated: bool = True
    is_approved: bool = False
    is_fuzzy: bool = False
    
    # Metadata
    source: Optional[str] = None
    translator: Optional[str] = None
    reviewer: Optional[str] = None
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    approved_at: Optional[datetime] = None
    
    # Flags
    plural: bool = False
    plural_forms: dict = Field(default_factory=dict)
    
    class Config:
        json_schema_extra = {
            "example": {
                "key": "welcome_message",
                "locale": "vi",
                "value": "Chào mừng đến với SDA System",
                "domain": "messages",
                "is_translated": True
            }
        }
