\"\"\"
AUTHENTICATOR - Xac thuc nguoi dung
\"\"\"

from typing import Optional, Dict
import logging
from datetime import datetime


class Authenticator:
    \"\"\"Xác thực người dùng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._users = {}
    
    def authenticate(self, username: str, password: str) -> Optional[Dict]:
        \"\"\"Xác thực người dùng\"\"\"
        if username not in self._users:
            return None
        
        user = self._users[username]
        
        # Kiểm tra mật khẩu
        from ..hashing import Hashing
        hasher = Hashing()
        
        if not hasher.verify(password, user['password_hash']):
            self.logger.warning(f"Failed login attempt for: {username}")
            return None
        
        # Cập nhật lần đăng nhập
        user['last_login'] = datetime.now().isoformat()
        
        return {
            'user_id': user['user_id'],
            'username': user['username'],
            'email': user.get('email'),
            'role': user.get('role', 'user'),
            'last_login': user['last_login']
        }
    
    def register(self, user_data: Dict) -> bool:
        \"\"\"Đăng ký người dùng\"\"\"
        if user_data.get('username') in self._users:
            return False
        
        from ..hashing import Hashing
        hasher = Hashing()
        
        self._users[user_data['username']] = {
            'user_id': user_data.get('user_id'),
            'username': user_data['username'],
            'password_hash': hasher.hash(user_data['password']),
            'email': user_data.get('email'),
            'role': user_data.get('role', 'user'),
            'created_at': datetime.now().isoformat(),
            'last_login': None,
            'active': True
        }
        
        self.logger.info(f"User registered: {user_data['username']}")
        return True
