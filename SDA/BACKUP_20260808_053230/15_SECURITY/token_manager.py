\"\"\"
TOKEN MANAGER - Quan ly token
\"\"\"

import jwt
import time
import uuid
from typing import Optional, Dict, Any
import logging


class TokenManager:
    \"\"\"Quản lý token JWT\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._secret_key = "sda-secret-key-2024"
        self._algorithm = "HS256"
        self._access_token_expiry = 3600  # 1 hour
        self._refresh_token_expiry = 86400 * 7  # 7 days
        self._blacklist = set()
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TokenManager initialized")
        return True
    
    def generate(self, user_id: str, data: Dict[str, Any] = None) -> Dict[str, str]:
        \"\"\"Tạo token\"\"\"
        # Access token
        access_payload = {
            'user_id': user_id,
            'type': 'access',
            'jti': str(uuid.uuid4()),
            'iat': time.time(),
            'exp': time.time() + self._access_token_expiry,
            'data': data or {}
        }
        
        # Refresh token
        refresh_payload = {
            'user_id': user_id,
            'type': 'refresh',
            'jti': str(uuid.uuid4()),
            'iat': time.time(),
            'exp': time.time() + self._refresh_token_expiry
        }
        
        access_token = jwt.encode(access_payload, self._secret_key, algorithm=self._algorithm)
        refresh_token = jwt.encode(refresh_payload, self._secret_key, algorithm=self._algorithm)
        
        return {
            'access_token': access_token,
            'refresh_token': refresh_token,
            'token_type': 'Bearer',
            'expires_in': self._access_token_expiry
        }
    
    def verify(self, token: str) -> Optional[Dict]:
        \"\"\"Xác minh token\"\"\"
        try:
            # Kiểm tra blacklist
            if token in self._blacklist:
                return None
            
            payload = jwt.decode(token, self._secret_key, algorithms=[self._algorithm])
            
            # Kiểm tra hết hạn
            if payload.get('exp', 0) < time.time():
                return None
            
            return payload
            
        except jwt.ExpiredSignatureError:
            self.logger.warning("Token expired")
            return None
        except jwt.InvalidTokenError as e:
            self.logger.warning(f"Invalid token: {e}")
            return None
    
    def refresh(self, refresh_token: str) -> Optional[Dict]:
        \"\"\"Làm mới token\"\"\"
        payload = self.verify(refresh_token)
        if not payload or payload.get('type') != 'refresh':
            return None
        
        user_id = payload.get('user_id')
        data = payload.get('data', {})
        
        # Hủy token cũ
        self._blacklist.add(refresh_token)
        
        return self.generate(user_id, data)
    
    def revoke(self, token: str) -> bool:
        \"\"\"Thu hồi token\"\"\"
        self._blacklist.add(token)
        self.logger.info(f"Token revoked: {token[:20]}...")
        return True
    
    def get_user_id(self, token: str) -> Optional[str]:
        \"\"\"Lấy user_id từ token\"\"\"
        payload = self.verify(token)
        return payload.get('user_id') if payload else None
    
    def is_blacklisted(self, token: str) -> bool:
        \"\"\"Kiểm tra token đã bị thu hồi\"\"\"
        return token in self._blacklist
