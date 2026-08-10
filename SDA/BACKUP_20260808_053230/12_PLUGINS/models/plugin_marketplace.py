\"\"\"
PLUGIN MARKETPLACE - Model marketplace plugin
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


class PluginMarketplace(BaseModel):
    \"\"\"Model marketplace plugin\"\"\"
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str
    code: str
    version: str
    description: Optional[str] = None
    
    # Publisher
    publisher: str
    publisher_email: Optional[str] = None
    
    # Pricing
    price: float = Field(default=0.0)
    currency: str = Field(default="USD")
    is_free: bool = True
    
    # Downloads
    download_url: str
    download_count: int = 0
    
    # Rating
    rating: float = Field(default=0.0, ge=0, le=5)
    rating_count: int = 0
    
    # Reviews
    reviews: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Compatibility
    compatible_versions: List[str] = Field(default_factory=list)
    min_version: str = "1.0.0"
    max_version: str = "2.0.0"
    
    # Status
    status: str = Field(default="published", description=\"published, draft, archived\")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Export Data Plugin",
                "code": "export_plugin",
                "version": "1.0.0",
                "publisher": "SDA Team",
                "price": 0.0,
                "is_free": True,
                "download_url": "https://marketplace.sda.com/plugins/export_plugin.zip"
            }
        }
