\"\"\"
ENCRYPTION - Ma hoa du lieu
\"\"\"

from typing import Optional
import base64
import hashlib
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import logging


class Encryption:
    \"\"\"Mã hóa dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._key = None
        self._cipher = None
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            # Tạo hoặc tải key
            self._key = self._load_or_generate_key()
            self._cipher = Fernet(self._key)
            self._initialized = True
            self.logger.info("Encryption initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize encryption: {e}")
            return False
    
    def _load_or_generate_key(self) -> bytes:
        \"\"\"Tải hoặc tạo key\"\"\"
        key_file = "encryption.key"
        if os.path.exists(key_file):
            with open(key_file, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(key)
            return key
    
    def encrypt(self, data: str) -> Optional[str]:
        \"\"\"Mã hóa dữ liệu\"\"\"
        if not self._initialized:
            self.initialize()
        
        try:
            encrypted = self._cipher.encrypt(data.encode())
            return base64.b64encode(encrypted).decode()
        except Exception as e:
            self.logger.error(f"Encryption failed: {e}")
            return None
    
    def decrypt(self, encrypted_data: str) -> Optional[str]:
        \"\"\"Giải mã dữ liệu\"\"\"
        if not self._initialized:
            self.initialize()
        
        try:
            encrypted = base64.b64decode(encrypted_data)
            decrypted = self._cipher.decrypt(encrypted)
            return decrypted.decode()
        except Exception as e:
            self.logger.error(f"Decryption failed: {e}")
            return None
    
    def encrypt_file(self, file_path: str) -> bool:
        \"\"\"Mã hóa file\"\"\"
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            encrypted = self._cipher.encrypt(data)
            
            with open(file_path + '.encrypted', 'wb') as f:
                f.write(encrypted)
            
            return True
        except Exception as e:
            self.logger.error(f"File encryption failed: {e}")
            return False
    
    def decrypt_file(self, file_path: str) -> bool:
        \"\"\"Giải mã file\"\"\"
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            decrypted = self._cipher.decrypt(data)
            
            original_path = file_path.replace('.encrypted', '')
            with open(original_path, 'wb') as f:
                f.write(decrypted)
            
            return True
        except Exception as e:
            self.logger.error(f"File decryption failed: {e}")
            return False
