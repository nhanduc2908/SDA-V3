\"\"\"
SUBSCRIPTION MODEL - Model dang ky
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Subscription(BaseModel):
    \"\"\"Model đăng ký\"\"\"
    
    id: Optional[str] = None
    customer_id: str
    plan_id: str
    plan_name: str
    
    # Pricing
    price: float
    currency: str = "VND"
    billing_cycle: str = "monthly"  # monthly, yearly
    
    # Status
    status: str = "active"  # active, inactive, cancelled, expired, pending
    
    # Dates
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    next_billing_date: Optional[datetime] = None
    
    # Features
    features: List[str] = Field(default_factory=list)
    limits: Dict[str, int] = Field(default_factory=dict)
    
    # Payment
    payment_method: Optional[str] = None
    payment_gateway: Optional[str] = None
    
    # Metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    class Config:
        json_schema_extra = {
            "example": {
                "customer_id": "CUS-001",
                "plan_id": "PLAN-001",
                "plan_name": "Pro Plan",
                "price": 500000,
                "currency": "VND",
                "billing_cycle": "monthly",
                "status": "active",
                "start_date": "2024-01-01T00:00:00"
            }
        }
