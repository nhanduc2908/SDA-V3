\"\"\"
SECURE STORAGE - Luu tru an toan
\"\"\"

import json
import os
import base64
from typing import Dict, Any, Optional
import logging


class SecureStorage:
    \"\"\"Lưu trữ dữ liệu an toàn\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._storage_dir = "secure_storage"
        self._encryption = None
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        if not os.path.exists(self._storage_dir):
            os.makedirs(self._storage_dir)
        
        from .encryption import Encryption
        self._encryption = Encryption()
        self._encryption.initialize()
        
        self._initialized = True
        self.logger.info("SecureStorage initialized")
        return True
    
    def save(self, key: str, data: Dict[str, Any]) -> bool:
        \"\"\"Lưu dữ liệu\"\"\"
        try:
            # Mã hóa dữ liệu
            json_data = json.dumps(data)
            encrypted = self._encryption.encrypt(json_data)
            
            # Lưu file
            file_path = f"{self._storage_dir}/{key}.enc"
            with open(file_path, 'w') as f:
                f.write(encrypted)
            
            return True
        except Exception as e:
            self.logger.error(f"Failed to save data: {e}")
            return False
    
    def load(self, key: str) -> Optional[Dict]:
        \"\"\"Tải dữ liệu\"\"\"
        try:
            file_path = f"{self._storage_dir}/{key}.enc"
            if not os.path.exists(file_path):
                return None
            
            with open(file_path, 'r') as f:
                encrypted = f.read()
            
            # Giải mã
            json_data = self._encryption.decrypt(encrypted)
            return json.loads(json_data)
            
        except Exception as e:
            self.logger.error(f"Failed to load data: {e}")
            return None
    
    def delete(self, key: str) -> bool:
        \"\"\"Xóa dữ liệu\"\"\"
        try:
            file_path = f"{self._storage_dir}/{key}.enc"
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception as e:
            self.logger.error(f"Failed to delete data: {e}")
            return False
    
    def list_keys(self) -> list:
        \"\"\"Danh sách khóa\"\"\"
        try:
            files = os.listdir(self._storage_dir)
            return [f.replace('.enc', '') for f in files if f.endswith('.enc')]
        except Exception as e:
            self.logger.error(f"Failed to list keys: {e}")
            return []
    
    def exists(self, key: str) -> bool:
        \"\"\"Kiểm tra tồn tại\"\"\"
        file_path = f"{self._storage_dir}/{key}.enc"
        return os.path.exists(file_path)
