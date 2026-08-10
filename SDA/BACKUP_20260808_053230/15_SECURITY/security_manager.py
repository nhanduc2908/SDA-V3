\"\"\"
SECURITY MANAGER - Quan ly bao mat trung tam
\"\"\"

from typing import Dict, Any, Optional
from datetime import datetime
import logging
from ..utils.singleton import Singleton


class SecurityManager(metaclass=Singleton):
    \"\"\"Quản lý bảo mật tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._security_level = "high"
        self._encryption_enabled = True
        self._mfa_enabled = True
        self._audit_enabled = True
        
        # Các module
        self.encryption = None
        self.hashing = None
        self.mfa_manager = None
        self.token_manager = None
        self.password_manager = None
        self.key_manager = None
        
        self._setup_logging()
    
    def _setup_logging(self):
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo hệ thống bảo mật\"\"\"
        try:
            from .encryption import Encryption
            from .hashing import Hashing
            from .mfa_manager import MFAManager
            from .token_manager import TokenManager
            from .password_manager import PasswordManager
            from .key_manager import KeyManager
            
            self.encryption = Encryption()
            self.hashing = Hashing()
            self.mfa_manager = MFAManager()
            self.token_manager = TokenManager()
            self.password_manager = PasswordManager()
            self.key_manager = KeyManager()
            
            self.encryption.initialize()
            self.hashing.initialize()
            self.mfa_manager.initialize()
            self.token_manager.initialize()
            self.password_manager.initialize()
            self.key_manager.initialize()
            
            self._initialized = True
            self.logger.info("SecurityManager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize SecurityManager: {e}")
            return False
    
    def encrypt_data(self, data: str) -> Optional[str]:
        \"\"\"Mã hóa dữ liệu\"\"\"
        if not self._encryption_enabled:
            return data
        return self.encryption.encrypt(data)
    
    def decrypt_data(self, encrypted_data: str) -> Optional[str]:
        \"\"\"Giải mã dữ liệu\"\"\"
        if not self._encryption_enabled:
            return encrypted_data
        return self.encryption.decrypt(encrypted_data)
    
    def hash_data(self, data: str) -> str:
        \"\"\"Băm dữ liệu\"\"\"
        return self.hashing.hash(data)
    
    def verify_hash(self, data: str, hash_value: str) -> bool:
        \"\"\"Xác minh băm\"\"\"
        return self.hashing.verify(data, hash_value)
    
    def generate_mfa_secret(self) -> str:
        \"\"\"Tạo secret MFA\"\"\"
        return self.mfa_manager.generate_secret()
    
    def verify_mfa(self, secret: str, token: str) -> bool:
        \"\"\"Xác minh MFA\"\"\"
        return self.mfa_manager.verify(secret, token)
    
    def generate_token(self, user_id: str, data: Dict = None) -> str:
        \"\"\"Tạo token\"\"\"
        return self.token_manager.generate(user_id, data)
    
    def verify_token(self, token: str) -> Optional[Dict]:
        \"\"\"Xác minh token\"\"\"
        return self.token_manager.verify(token)
    
    def get_status(self) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái\"\"\"
        return {
            'initialized': self._initialized,
            'security_level': self._security_level,
            'encryption_enabled': self._encryption_enabled,
            'mfa_enabled': self._mfa_enabled,
            'audit_enabled': self._audit_enabled
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'security_manager': self._initialized,
            'encryption': self.encryption is not None,
            'hashing': self.hashing is not None,
            'mfa': self.mfa_manager is not None,
            'token': self.token_manager is not None,
            'password': self.password_manager is not None,
            'key': self.key_manager is not None
        }
