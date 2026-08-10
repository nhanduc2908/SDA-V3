\"\"\"
INVOICE MANAGER - Quan ly hoa don
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class InvoiceManager:
    \"\"\"Quản lý hóa đơn\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._invoices = {}
        self._counter = 1
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("InvoiceManager initialized")
        return True
    
    def create_invoice(self, data: Dict) -> Dict:
        \"\"\"Tạo hóa đơn\"\"\"
        from .models.invoice import Invoice
        
        invoice_number = f"INV-{datetime.now().strftime('%Y%m')}-{str(self._counter).zfill(4)}"
        self._counter += 1
        
        items = data.get('items', [])
        subtotal = sum(item.get('quantity', 1) * item.get('unit_price', 0) for item in items)
        tax = subtotal * data.get('tax_rate', 0.1)
        discount = data.get('discount', 0)
        total = subtotal + tax - discount
        
        invoice = Invoice(
            invoice_number=invoice_number,
            customer_id=data.get('customer_id'),
            customer_name=data.get('customer_name'),
            customer_email=data.get('customer_email'),
            company=data.get('company'),
            address=data.get('address'),
            tax_code=data.get('tax_code'),
            items=items,
            subtotal=subtotal,
            tax=tax,
            discount=discount,
            total=total,
            currency=data.get('currency', 'VND'),
            due_date=data.get('due_date'),
            notes=data.get('notes'),
            metadata=data.get('metadata', {})
        )
        
        self._invoices[invoice.id] = invoice
        self.logger.info(f"Invoice created: {invoice.invoice_number}")
        return invoice.dict()
    
    def get_invoice(self, invoice_id: str) -> Optional[Dict]:
        \"\"\"Lấy hóa đơn\"\"\"
        invoice = self._invoices.get(invoice_id)
        return invoice.dict() if invoice else None
    
    def get_invoice_by_number(self, invoice_number: str) -> Optional[Dict]:
        \"\"\"Lấy hóa đơn theo số\"\"\"
        for invoice in self._invoices.values():
            if invoice.invoice_number == invoice_number:
                return invoice.dict()
        return None
    
    def get_all_invoices(self, customer_id: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả hóa đơn\"\"\"
        invoices = list(self._invoices.values())
        if customer_id:
            invoices = [i for i in invoices if i.customer_id == customer_id]
        return [i.dict() for i in invoices]
    
    def update_invoice(self, invoice_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật hóa đơn\"\"\"
        if invoice_id not in self._invoices:
            return None
        
        invoice = self._invoices[invoice_id]
        for key, value in data.items():
            if hasattr(invoice, key):
                setattr(invoice, key, value)
        
        invoice.updated_at = datetime.now()
        self.logger.info(f"Invoice updated: {invoice_id}")
        return invoice.dict()
    
    def mark_paid(self, invoice_id: str, payment_id: str) -> Optional[Dict]:
        \"\"\"Đánh dấu đã thanh toán\"\"\"
        return self.update_invoice(invoice_id, {
            'status': 'paid',
            'paid_at': datetime.now(),
            'payment_id': payment_id
        })
    
    def mark_sent(self, invoice_id: str) -> Optional[Dict]:
        \"\"\"Đánh dấu đã gửi\"\"\"
        return self.update_invoice(invoice_id, {'status': 'sent'})
    
    def get_pending_invoices(self) -> List[Dict]:
        \"\"\"Lấy hóa đơn chưa thanh toán\"\"\"
        return [i.dict() for i in self._invoices.values() if i.status in ['draft', 'sent']]
    
    def get_overdue_invoices(self) -> List[Dict]:
        \"\"\"Lấy hóa đơn quá hạn\"\"\"
        now = datetime.now()
        overdue = []
        for invoice in self._invoices.values():
            if invoice.status in ['draft', 'sent'] and invoice.due_date and invoice.due_date < now:
                overdue.append(invoice.dict())
        return overdue
