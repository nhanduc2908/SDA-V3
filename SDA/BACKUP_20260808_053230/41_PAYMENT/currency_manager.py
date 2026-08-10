\"\"\"
CURRENCY MANAGER - Quan ly tien te
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class CurrencyManager:
    \"\"\"Quản lý tiền tệ\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._currencies = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_currencies()
        self._initialized = True
        self.logger.info("CurrencyManager initialized")
        return True
    
    def _load_default_currencies(self):
        \"\"\"Tải tiền tệ mặc định\"\"\"
        self._currencies = {
            'VND': {
                'code': 'VND',
                'name': 'Vietnamese Dong',
                'symbol': '₫',
                'decimals': 0,
                'rate_to_usd': 0.000041,
                'is_default': True
            },
            'USD': {
                'code': 'USD',
                'name': 'US Dollar',
                'symbol': '$',
                'decimals': 2,
                'rate_to_usd': 1.0,
                'is_default': False
            },
            'EUR': {
                'code': 'EUR',
                'name': 'Euro',
                'symbol': '€',
                'decimals': 2,
                'rate_to_usd': 1.08,
                'is_default': False
            },
            'JPY': {
                'code': 'JPY',
                'name': 'Japanese Yen',
                'symbol': '¥',
                'decimals': 0,
                'rate_to_usd': 0.0067,
                'is_default': False
            }
        }
    
    def get_currency(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin tiền tệ\"\"\"
        return self._currencies.get(code)
    
    def get_default_currency(self) -> Dict:
        \"\"\"Lấy tiền tệ mặc định\"\"\"
        for currency in self._currencies.values():
            if currency.get('is_default', False):
                return currency
        return self._currencies.get('VND', {})
    
    def get_all_currencies(self) -> List[Dict]:
        \"\"\"Lấy tất cả tiền tệ\"\"\"
        return list(self._currencies.values())
    
    def format_amount(self, amount: float, currency_code: str = 'VND') -> str:
        \"\"\"Định dạng số tiền\"\"\"
        currency = self.get_currency(currency_code)
        if not currency:
            currency = self.get_default_currency()
        
        decimals = currency.get('decimals', 0)
        symbol = currency.get('symbol', '')
        
        if decimals == 0:
            formatted = f"{int(amount):,}"
        else:
            formatted = f"{amount:,.{decimals}f}"
        
        return f"{symbol}{formatted}"
    
    def convert_to_usd(self, amount: float, from_currency: str = 'VND') -> float:
        \"\"\"Chuyển đổi sang USD\"\"\"
        currency = self.get_currency(from_currency)
        if not currency:
            return amount
        
        rate = currency.get('rate_to_usd', 0)
        return amount * rate
    
    def convert_from_usd(self, amount: float, to_currency: str = 'VND') -> float:
        \"\"\"Chuyển đổi từ USD\"\"\"
        currency = self.get_currency(to_currency)
        if not currency:
            return amount
        
        rate = currency.get('rate_to_usd', 0)
        if rate > 0:
            return amount / rate
        return amount
