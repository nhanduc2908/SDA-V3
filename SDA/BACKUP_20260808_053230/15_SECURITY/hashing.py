\"\"\"
HASHING - Bam du lieu
\"\"\"

import hashlib
import bcrypt
import logging
from typing import Optional


class Hashing:
    \"\"\"Băm dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._algorithms = {
            'md5': hashlib.md5,
            'sha1': hashlib.sha1,
            'sha256': hashlib.sha256,
            'sha512': hashlib.sha512,
            'bcrypt': self._bcrypt_hash
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("Hashing initialized")
        return True
    
    def hash(self, data: str, algorithm: str = "sha256") -> str:
        \"\"\"Băm dữ liệu\"\"\"
        if algorithm == "bcrypt":
            return self._bcrypt_hash(data)
        
        hash_func = self._algorithms.get(algorithm)
        if not hash_func:
            hash_func = hashlib.sha256
        
        return hash_func(data.encode()).hexdigest()
    
    def _bcrypt_hash(self, data: str) -> str:
        \"\"\"Băm với bcrypt\"\"\"
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(data.encode(), salt).decode()
    
    def verify(self, data: str, hash_value: str) -> bool:
        \"\"\"Xác minh băm\"\"\"
        try:
            # Kiểm tra bcrypt
            if hash_value.startswith(''):
                return bcrypt.checkpw(data.encode(), hash_value.encode())
            
            # Kiểm tra các hash khác
            for algorithm in ['sha256', 'sha512', 'md5', 'sha1']:
                if self.hash(data, algorithm) == hash_value:
                    return True
            
            return False
        except Exception as e:
            self.logger.error(f"Verification failed: {e}")
            return False
    
    def get_supported_algorithms(self) -> list:
        \"\"\"Lấy danh sách thuật toán\"\"\"
        return list(self._algorithms.keys())
