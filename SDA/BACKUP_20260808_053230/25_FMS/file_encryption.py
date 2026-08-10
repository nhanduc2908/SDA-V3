\"\"\"
FILE ENCRYPTION - Ma hoa file
\"\"\"

from typing import Dict, Any, Optional
import logging
import os
from cryptography.fernet import Fernet


class FileEncryption:
    \"\"\"Mã hóa file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._key = None
        self._cipher = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_key()
        self._initialized = True
        self.logger.info("FileEncryption initialized")
        return True
    
    def _load_key(self):
        \"\"\"Tải khóa mã hóa\"\"\"
        key_file = "encryption.key"
        
        if os.path.exists(key_file):
            with open(key_file, 'rb') as f:
                self._key = f.read()
        else:
            self._key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(self._key)
        
        self._cipher = Fernet(self._key)
    
    def encrypt_file(self, file_path: str) -> Optional[str]:
        \"\"\"Mã hóa file\"\"\"
        if not os.path.exists(file_path):
            return None
        
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            encrypted_data = self._cipher.encrypt(data)
            output_path = file_path + '.enc'
            
            with open(output_path, 'wb') as f:
                f.write(encrypted_data)
            
            self.logger.info(f"File encrypted: {file_path}")
            return output_path
            
        except Exception as e:
            self.logger.error(f"Failed to encrypt file: {e}")
            return None
    
    def decrypt_file(self, file_path: str) -> Optional[str]:
        \"\"\"Giải mã file\"\"\"
        if not os.path.exists(file_path) or not file_path.endswith('.enc'):
            return None
        
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            decrypted_data = self._cipher.decrypt(data)
            output_path = file_path[:-4]  # Remove .enc
            
            with open(output_path, 'wb') as f:
                f.write(decrypted_data)
            
            self.logger.info(f"File decrypted: {file_path}")
            return output_path
            
        except Exception as e:
            self.logger.error(f"Failed to decrypt file: {e}")
            return None
    
    def is_encrypted(self, file_path: str) -> bool:
        \"\"\"Kiểm tra file đã mã hóa\"\"\"
        return file_path.endswith('.enc')
    
    def get_key(self) -> bytes:
        \"\"\"Lấy khóa mã hóa\"\"\"
        return self._key
