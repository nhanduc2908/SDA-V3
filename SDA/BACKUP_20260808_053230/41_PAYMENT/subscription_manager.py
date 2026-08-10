\"\"\"
SUBSCRIPTION MANAGER - Quan ly dang ky
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime, timedelta


class SubscriptionManager:
    \"\"\"Quản lý đăng ký\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._subscriptions = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("SubscriptionManager initialized")
        return True
    
    def create_subscription(self, data: Dict) -> Dict:
        \"\"\"Tạo đăng ký\"\"\"
        from .models.subscription import Subscription
        
        subscription = Subscription(
            customer_id=data.get('customer_id'),
            plan_id=data.get('plan_id'),
            plan_name=data.get('plan_name', 'Basic'),
            price=data.get('price', 0),
            currency=data.get('currency', 'VND'),
            billing_cycle=data.get('billing_cycle', 'monthly'),
            features=data.get('features', []),
            limits=data.get('limits', {}),
            payment_method=data.get('payment_method'),
            payment_gateway=data.get('payment_gateway'),
            start_date=datetime.now(),
            next_billing_date=self._calculate_next_billing(data.get('billing_cycle', 'monthly'))
        )
        
        self._subscriptions[subscription.id] = subscription
        self.logger.info(f"Subscription created: {subscription.id}")
        return subscription.dict()
    
    def _calculate_next_billing(self, billing_cycle: str) -> datetime:
        \"\"\"Tính ngày thanh toán tiếp theo\"\"\"
        now = datetime.now()
        if billing_cycle == 'monthly':
            return now + timedelta(days=30)
        elif billing_cycle == 'yearly':
            return now + timedelta(days=365)
        else:
            return now + timedelta(days=30)
    
    def get_subscription(self, subscription_id: str) -> Optional[Dict]:
        \"\"\"Lấy đăng ký\"\"\"
        subscription = self._subscriptions.get(subscription_id)
        return subscription.dict() if subscription else None
    
    def get_subscriptions_by_customer(self, customer_id: str) -> List[Dict]:
        \"\"\"Lấy đăng ký của khách hàng\"\"\"
        return [s.dict() for s in self._subscriptions.values() if s.customer_id == customer_id]
    
    def update_subscription(self, subscription_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật đăng ký\"\"\"
        if subscription_id not in self._subscriptions:
            return None
        
        subscription = self._subscriptions[subscription_id]
        for key, value in data.items():
            if hasattr(subscription, key):
                setattr(subscription, key, value)
        
        subscription.updated_at = datetime.now()
        self.logger.info(f"Subscription updated: {subscription_id}")
        return subscription.dict()
    
    def cancel_subscription(self, subscription_id: str) -> Optional[Dict]:
        \"\"\"Hủy đăng ký\"\"\"
        return self.update_subscription(subscription_id, {
            'status': 'cancelled',
            'end_date': datetime.now()
        })
    
    def activate_subscription(self, subscription_id: str) -> Optional[Dict]:
        \"\"\"Kích hoạt đăng ký\"\"\"
        return self.update_subscription(subscription_id, {
            'status': 'active',
            'start_date': datetime.now(),
            'next_billing_date': self._calculate_next_billing('monthly')
        })
    
    def process_renewals(self) -> int:
        \"\"\"Xử lý gia hạn\"\"\"
        renewed = 0
        now = datetime.now()
        
        for subscription in self._subscriptions.values():
            if subscription.status == 'active' and subscription.next_billing_date <= now:
                # Gia hạn
                subscription.next_billing_date = self._calculate_next_billing(subscription.billing_cycle)
                renewed += 1
        
        self.logger.info(f"Processed {renewed} renewals")
        return renewed
    
    def get_active_subscriptions(self) -> List[Dict]:
        \"\"\"Lấy đăng ký đang hoạt động\"\"\"
        return [s.dict() for s in self._subscriptions.values() if s.status == 'active']
