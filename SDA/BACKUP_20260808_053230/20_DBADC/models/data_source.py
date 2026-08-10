\"\"\"
DATA SOURCE MODEL - Model nguon du lieu
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class DataSource(BaseModel):
    \"\"\"Model nguồn dữ liệu\"\"\"
    
    id: Optional[int] = None
    name: str
    type: str  # postgresql, mysql, mongodb, oracle, sqlserver, elasticsearch, file, api
    description: Optional[str] = None
    
    # Connection
    host: str
    port: int
    database: str
    username: Optional[str] = None
    password: Optional[str] = None
    connection_string: Optional[str] = None
    
    # Configuration
    pool_size: int = 10
    timeout: int = 30
    ssl_mode: Optional[str] = None
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    is_active: bool = True
    
    # Statistics
    total_tables: int = 0
    total_records: int = 0
    last_sync: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "production_db",
                "type": "postgresql",
                "host": "localhost",
                "port": 5432,
                "database": "sda_prod",
                "username": "sda_user",
                "pool_size": 10
            }
        }
