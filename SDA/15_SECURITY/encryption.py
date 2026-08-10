"""
ENCRYPTION - Ma hoa du lieu
"""

from pathlib import Path
from typing import Optional
import base64
import os
from cryptography.fernet import Fernet
import logging


class Encryption:
    """Mã hóa dữ liệu"""
    
    def __init__(self, key_file: Optional[Path] = None):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._key = None
        self._cipher = None
        configured = key_file or os.getenv("SDA_ENCRYPTION_KEY_FILE") or Path("keys") / "encryption.key"
        self._key_file = Path(configured).expanduser().resolve()
    
    def initialize(self) -> bool:
        """Khởi tạo"""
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
        """Tải hoặc tạo key"""
        self._key_file.parent.mkdir(parents=True, exist_ok=True)
        if self._key_file.is_file():
            key = self._key_file.read_bytes()
            # Validate before accepting a corrupted or truncated key file.
            Fernet(key)
            return key

        key = Fernet.generate_key()
        try:
            with open(self._key_file, "xb") as handle:
                handle.write(key)
                handle.flush()
                os.fsync(handle.fileno())
            try:
                self._key_file.chmod(0o600)
            except OSError:
                pass
            return key
        except FileExistsError:
            # Another process won the creation race; use and validate its key.
            existing = self._key_file.read_bytes()
            Fernet(existing)
            return existing
    
    def encrypt(self, data: str) -> Optional[str]:
        """Mã hóa dữ liệu"""
        if not self._initialized:
            self.initialize()
        
        try:
            encrypted = self._cipher.encrypt(data.encode())
            return base64.b64encode(encrypted).decode()
        except Exception as e:
            self.logger.error(f"Encryption failed: {e}")
            return None
    
    def decrypt(self, encrypted_data: str) -> Optional[str]:
        """Giải mã dữ liệu"""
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
        """Mã hóa file"""
        if not self._initialized and not self.initialize():
            return False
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
        """Giải mã file"""
        if not self._initialized and not self.initialize():
            return False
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
