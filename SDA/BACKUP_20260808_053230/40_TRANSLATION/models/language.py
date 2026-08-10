\"\"\"
LANGUAGE MODEL - Model ngon ngu
\"\"\"

from typing import Optional
from pydantic import BaseModel, Field


class Language(BaseModel):
    \"\"\"Model ngôn ngữ\"\"\"
    
    code: str  # vi, en, ja, zh
    name: str
    native_name: str
    direction: str = "ltr"  # ltr, rtl
    
    # Status
    is_active: bool = True
    is_default: bool = False
    is_rtl: bool = False
    
    # Metadata
    region: Optional[str] = None
    fallback: Optional[str] = None
    
    # Statistics
    translation_count: int = 0
    completion_percent: float = 0.0
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": "vi",
                "name": "Vietnamese",
                "native_name": "Tiếng Việt",
                "direction": "ltr",
                "is_default": True,
                "region": "VN"
            }
        }
