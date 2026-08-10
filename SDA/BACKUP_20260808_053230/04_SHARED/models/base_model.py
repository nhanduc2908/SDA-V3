\"\"\"
BASE MODEL - Base Model cho SDA
\"\"\"

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class BaseModelSDA(BaseModel):
    id: Optional[int] = Field(default=None, description="ID")
    created_at: Optional[datetime] = Field(default_factory=datetime.now, description="Ngay tao")
    updated_at: Optional[datetime] = Field(default_factory=datetime.now, description="Ngay cap nhat")
    
    class Config:
        from_attributes = True
