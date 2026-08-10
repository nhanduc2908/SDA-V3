\"\"\"
INVOICE MODEL - Model hoa don
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Invoice(BaseModel):
    \"\"\"Model hóa đơn\"\"\"
    
    id: Optional[str] = None
    invoice_number: str
    customer_id: str
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    
    # Billing info
    company: Optional[str] = None
    address: Optional[str] = None
    tax_code: Optional[str] = None
    
    # Items
    items: List[Dict[str, Any]] = Field(default_factory=list)
    
    # Amounts
    subtotal: float = 0.0
    tax: float = 0.0
    discount: float = 0.0
    total: float = 0.0
    currency: str = "VND"
    
    # Status
    status: str = "draft"  # draft, sent, paid, overdue, cancelled
    
    # Dates
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    paid_at: Optional[datetime] = None
    
    # Payment
    payment_id: Optional[str] = None
    
    # Metadata
    notes: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    class Config:
        json_schema_extra = {
            "example": {
                "invoice_number": "INV-202401-001",
                "customer_id": "CUS-001",
                "customer_name": "Nguyen Van A",
                "items": [
                    {"description": "SDA Pro Plan", "quantity": 1, "unit_price": 500000}
                ],
                "subtotal": 500000,
                "tax": 50000,
                "total": 550000,
                "currency": "VND",
                "status": "paid"
            }
        }
