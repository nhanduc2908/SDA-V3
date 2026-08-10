\"\"\"
PAYMENT MANAGER - Quan ly Payment chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
from ..utils.singleton import Singleton


class PaymentManager(metaclass=Singleton):
    \"\"\"Quản lý Payment tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._payments = {}
        self._invoices = {}
        self._subscriptions = {}
        self._transactions = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Payment Manager\"\"\"
        try:
            from .billing_manager import BillingManager
            from .invoice_manager import InvoiceManager
            from .transaction_manager import TransactionManager
            from .payment_gateway import PaymentGateway
            from .subscription_manager import SubscriptionManager
            
            self.billing_manager = BillingManager()
            self.invoice_manager = InvoiceManager()
            self.transaction_manager = TransactionManager()
            self.payment_gateway = PaymentGateway()
            self.subscription_manager = SubscriptionManager()
            
            self.billing_manager.initialize()
            self.invoice_manager.initialize()
            self.transaction_manager.initialize()
            self.payment_gateway.initialize()
            self.subscription_manager.initialize()
            
            self._load_default_plans()
            self._initialized = True
            self.logger.info("Payment Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Payment Manager: {e}")
            return False
    
    def _load_default_plans(self):
        \"\"\"Tải gói mặc định\"\"\"
        from .models.plan import Plan
        
        default_plans = [
            {
                'id': 'PLAN-001',
                'name': 'Basic',
                'description': 'Gói cơ bản',
                'price': 0,
                'currency': 'VND',
                'billing_cycle': 'monthly',
                'features': ['Basic analytics', '100 documents', '1 user'],
                'limits': {'documents': 100, 'users': 1}
            },
            {
                'id': 'PLAN-002',
                'name': 'Pro',
                'description': 'Gói chuyên nghiệp',
                'price': 500000,
                'currency': 'VND',
                'billing_cycle': 'monthly',
                'features': ['Advanced analytics', '1000 documents', '5 users', 'API access'],
                'limits': {'documents': 1000, 'users': 5}
            },
            {
                'id': 'PLAN-003',
                'name': 'Enterprise',
                'description': 'Gói doanh nghiệp',
                'price': 2000000,
                'currency': 'VND',
                'billing_cycle': 'monthly',
                'features': ['All features', 'Unlimited documents', 'Unlimited users', 'AI/ML', 'Custom integration'],
                'limits': {'documents': -1, 'users': -1}
            }
        ]
        
        for plan_data in default_plans:
            plan = Plan(**plan_data)
            self._plans[plan.id] = plan
    
    def get_payments(self, customer_id: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách thanh toán\"\"\"
        payments = list(self._payments.values())
        if customer_id:
            payments = [p for p in payments if p.customer_id == customer_id]
        return [p.dict() for p in payments]
    
    def get_invoices(self, customer_id: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách hóa đơn\"\"\"
        invoices = list(self._invoices.values())
        if customer_id:
            invoices = [i for i in invoices if i.customer_id == customer_id]
        return [i.dict() for i in invoices]
    
    def get_subscriptions(self, customer_id: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách đăng ký\"\"\"
        subscriptions = list(self._subscriptions.values())
        if customer_id:
            subscriptions = [s for s in subscriptions if s.customer_id == customer_id]
        return [s.dict() for s in subscriptions]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_payments = len(self._payments)
        total_revenue = sum(p.amount for p in self._payments.values() if p.status == 'completed')
        total_invoices = len(self._invoices)
        active_subscriptions = len([s for s in self._subscriptions.values() if s.status == 'active'])
        
        return {
            'total_payments': total_payments,
            'total_revenue': total_revenue,
            'total_invoices': total_invoices,
            'active_subscriptions': active_subscriptions,
            'total_subscriptions': len(self._subscriptions)
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'payment_manager': self._initialized,
            'billing_manager': hasattr(self, 'billing_manager'),
            'invoice_manager': hasattr(self, 'invoice_manager'),
            'transaction_manager': hasattr(self, 'transaction_manager'),
            'payment_gateway': hasattr(self, 'payment_gateway'),
            'subscription_manager': hasattr(self, 'subscription_manager')
        }
