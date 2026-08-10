\"\"\"
PAYMENT MODEL - Model thanh toan
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Payment(BaseModel):
    \"\"\"Model thanh toán\"\"\"
    
    id: Optional[str] = None
    transaction_id: str
    amount: float
    currency: str = "VND"
    
    # Payment method
    method: str  # credit_card, bank_transfer, momo, vnpay, paypal, stripe
    
    # Status
    status: str = "pending"  # pending, processing, completed, failed, refunded
    
    # Customer
    customer_id: str
    customer_email: Optional[str] = None
    customer_name: Optional[str] = None
    
    # Description
    description: Optional[str] = None
    invoice_id: Optional[str] = None
    
    # Gateway
    gateway: str
    gateway_transaction_id: Optional[str] = None
    
    # Metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    paid_at: Optional[datetime] = None
    refunded_at: Optional[datetime] = None
    
    # Receipt
    receipt_url: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "transaction_id": "TX-202401-001",
                "amount": 500000,
                "currency": "VND",
                "method": "momo",
                "customer_id": "CUS-001",
                "status": "completed",
                "gateway": "momo"
            }
        }
