\"\"\"
DISCOUNT MANAGER - Quan ly giam gia
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime, timedelta


class DiscountManager:
    \"\"\"Quản lý giảm giá\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._discounts = {}
        self._coupons = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_coupons()
        self._initialized = True
        self.logger.info("DiscountManager initialized")
        return True
    
    def _load_default_coupons(self):
        \"\"\"Tải coupon mặc định\"\"\"
        self._coupons = {
            'WELCOME10': {
                'code': 'WELCOME10',
                'type': 'percentage',
                'value': 10,
                'description': '10% off for new customers',
                'valid_from': datetime.now(),
                'valid_to': datetime.now() + timedelta(days=30),
                'max_uses': 100,
                'used_count': 0,
                'is_active': True
            },
            'SAVE20': {
                'code': 'SAVE20',
                'type': 'percentage',
                'value': 20,
                'description': '20% off on Pro plan',
                'valid_from': datetime.now(),
                'valid_to': datetime.now() + timedelta(days=90),
                'max_uses': 50,
                'used_count': 0,
                'is_active': True
            }
        }
    
    def create_coupon(self, data: Dict) -> Dict:
        \"\"\"Tạo coupon\"\"\"
        coupon = {
            'code': data.get('code', f"COUPON-{uuid.uuid4().hex[:6]}"),
            'type': data.get('type', 'percentage'),  # percentage, fixed
            'value': data.get('value', 0),
            'description': data.get('description', ''),
            'valid_from': data.get('valid_from', datetime.now()),
            'valid_to': data.get('valid_to'),
            'max_uses': data.get('max_uses', 0),
            'used_count': 0,
            'is_active': data.get('is_active', True),
            'created_at': datetime.now()
        }
        
        self._coupons[coupon['code']] = coupon
        self.logger.info(f"Coupon created: {coupon['code']}")
        return coupon
    
    def validate_coupon(self, code: str, amount: float = 0) -> Dict:
        \"\"\"Xác thực coupon\"\"\"
        coupon = self._coupons.get(code)
        
        if not coupon:
            return {'valid': False, 'message': 'Coupon not found'}
        
        if not coupon['is_active']:
            return {'valid': False, 'message': 'Coupon is inactive'}
        
        if coupon['valid_to'] and datetime.now() > coupon['valid_to']:
            return {'valid': False, 'message': 'Coupon has expired'}
        
        if coupon['max_uses'] > 0 and coupon['used_count'] >= coupon['max_uses']:
            return {'valid': False, 'message': 'Coupon has been fully used'}
        
        # Tính giá trị giảm
        discount = 0
        if coupon['type'] == 'percentage':
            discount = amount * coupon['value'] / 100
        elif coupon['type'] == 'fixed':
            discount = min(coupon['value'], amount)
        
        return {
            'valid': True,
            'discount': discount,
            'code': code,
            'type': coupon['type'],
            'value': coupon['value']
        }
    
    def use_coupon(self, code: str) -> bool:
        \"\"\"Sử dụng coupon\"\"\"
        if code in self._coupons:
            self._coupons[code]['used_count'] += 1
            self.logger.info(f"Coupon used: {code}")
            return True
        return False
    
    def get_coupon(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy coupon\"\"\"
        return self._coupons.get(code)
    
    def get_all_coupons(self) -> List[Dict]:
        \"\"\"Lấy tất cả coupon\"\"\"
        return list(self._coupons.values())
    
    def deactivate_coupon(self, code: str) -> bool:
        \"\"\"Vô hiệu hóa coupon\"\"\"
        if code in self._coupons:
            self._coupons[code]['is_active'] = False
            self.logger.info(f"Coupon deactivated: {code}")
            return True
        return False
