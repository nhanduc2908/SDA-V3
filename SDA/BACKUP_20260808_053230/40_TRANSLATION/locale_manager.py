\"\"\"
LOCALE MANAGER - Quan ly Locale
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class LocaleManager:
    \"\"\"Quản lý locale\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._locales = {}
        self._current_locale = "vi_VN"
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_locales()
        self._initialized = True
        self.logger.info("LocaleManager initialized")
        return True
    
    def _load_default_locales(self):
        \"\"\"Tải locales mặc định\"\"\"
        self._locales = {
            'vi_VN': {
                'name': 'Vietnamese (Vietnam)',
                'language': 'vi',
                'country': 'VN',
                'date_format': '%d/%m/%Y',
                'time_format': '%H:%M:%S',
                'datetime_format': '%d/%m/%Y %H:%M:%S',
                'currency': 'VND',
                'decimal_separator': ',',
                'thousands_separator': '.'
            },
            'en_US': {
                'name': 'English (US)',
                'language': 'en',
                'country': 'US',
                'date_format': '%m/%d/%Y',
                'time_format': '%I:%M:%S %p',
                'datetime_format': '%m/%d/%Y %I:%M:%S %p',
                'currency': 'USD',
                'decimal_separator': '.',
                'thousands_separator': ','
            },
            'ja_JP': {
                'name': 'Japanese (Japan)',
                'language': 'ja',
                'country': 'JP',
                'date_format': '%Y/%m/%d',
                'time_format': '%H:%M:%S',
                'datetime_format': '%Y/%m/%d %H:%M:%S',
                'currency': 'JPY',
                'decimal_separator': '.',
                'thousands_separator': ','
            }
        }
    
    def set_locale(self, locale: str) -> bool:
        \"\"\"Set locale\"\"\"
        if locale in self._locales:
            self._current_locale = locale
            self.logger.info(f"Locale changed to: {locale}")
            return True
        return False
    
    def get_locale(self) -> str:
        \"\"\"Lấy locale hiện tại\"\"\"
        return self._current_locale
    
    def get_locale_info(self, locale: str = None) -> Dict:
        \"\"\"Lấy thông tin locale\"\"\"
        if not locale:
            locale = self._current_locale
        return self._locales.get(locale, {})
    
    def get_all_locales(self) -> List[Dict]:
        \"\"\"Lấy tất cả locales\"\"\"
        return [{'code': k, **v} for k, v in self._locales.items()]
    
    def format_date(self, date: datetime, locale: str = None) -> str:
        \"\"\"Định dạng ngày\"\"\"
        info = self.get_locale_info(locale)
        format_str = info.get('date_format', '%Y-%m-%d')
        return date.strftime(format_str)
    
    def format_datetime(self, date: datetime, locale: str = None) -> str:
        \"\"\"Định dạng ngày giờ\"\"\"
        info = self.get_locale_info(locale)
        format_str = info.get('datetime_format', '%Y-%m-%d %H:%M:%S')
        return date.strftime(format_str)
    
    def format_currency(self, amount: float, locale: str = None) -> str:
        \"\"\"Định dạng tiền tệ\"\"\"
        info = self.get_locale_info(locale)
        currency = info.get('currency', 'USD')
        decimal = info.get('decimal_separator', '.')
        thousands = info.get('thousands_separator', ',')
        
        formatted = f"{amount:,.2f}".replace(',', 'X').replace('.', decimal).replace('X', thousands)
        return f"{formatted} {currency}"
