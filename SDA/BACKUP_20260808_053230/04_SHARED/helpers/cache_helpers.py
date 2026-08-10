\"\"\"
CACHE HELPERS - Cache Helpers
\"\"\"

import time
from typing import Any, Optional, Dict

class CacheHelpers:
    _cache: Dict[str, Dict[str, Any]] = {}
    
    @classmethod
    def set(cls, key: str, value: Any, ttl: int = 300):
        cls._cache[key] = {'value': value, 'expire': time.time() + ttl}
    
    @classmethod
    def get(cls, key: str) -> Optional[Any]:
        if key not in cls._cache: return None
        data = cls._cache[key]
        if time.time() > data['expire']:
            del cls._cache[key]
            return None
        return data['value']
    
    @classmethod
    def delete(cls, key: str):
        if key in cls._cache: del cls._cache[key]
    
    @classmethod
    def clear(cls):
        cls._cache.clear()
    
    @classmethod
    def exists(cls, key: str) -> bool:
        if key not in cls._cache: return False
        data = cls._cache[key]
        if time.time() > data['expire']:
            del cls._cache[key]
            return False
        return True
    
    @classmethod
    def get_stats(cls) -> Dict[str, Any]:
        total = len(cls._cache)
        expired = 0
        valid = 0
        for key, data in list(cls._cache.items()):
            if time.time() > data['expire']:
                expired += 1
                del cls._cache[key]
            else:
                valid += 1
        return {'total_keys': total, 'valid_keys': valid, 'expired_keys': expired, 'keys': list(cls._cache.keys())}
