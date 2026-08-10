\"\"\"
TRANSLATION CACHE - Cache dich thuật
\"\"\"

from typing import Dict, Any, Optional
import logging
import time


class TranslationCache:
    \"\"\"Cache bản dịch\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._cache = {}
        self._ttl = 3600  # 1 hour
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TranslationCache initialized")
        return True
    
    def get(self, key: str, locale: str) -> Optional[str]:
        \"\"\"Lấy từ cache\"\"\"
        cache_key = f"{locale}:{key}"
        
        if cache_key not in self._cache:
            return None
        
        value, timestamp = self._cache[cache_key]
        if time.time() - timestamp > self._ttl:
            del self._cache[cache_key]
            return None
        
        return value
    
    def set(self, key: str, locale: str, value: str) -> bool:
        \"\"\"Lưu vào cache\"\"\"
        cache_key = f"{locale}:{key}"
        self._cache[cache_key] = (value, time.time())
        return True
    
    def clear(self, locale: str = None) -> bool:
        \"\"\"Xóa cache\"\"\"
        if locale:
            keys_to_delete = [k for k in self._cache.keys() if k.startswith(f"{locale}:")]
            for key in keys_to_delete:
                del self._cache[key]
            self.logger.info(f"Cache cleared for locale: {locale}")
        else:
            self._cache = {}
            self.logger.info("Cache cleared for all locales")
        
        return True
    
    def get_stats(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'cache_size': len(self._cache),
            'ttl_seconds': self._ttl
        }
