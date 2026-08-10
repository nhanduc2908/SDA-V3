\"\"\"
USER MANAGER - Quan ly nguoi dung
\"\"\"

from typing import List, Dict, Optional, Any
from datetime import datetime
import logging
import uuid
from ..models.user import User


class UserManager:
    \"\"\"Quản lý người dùng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._users = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_users()
        self._initialized = True
        self.logger.info(f"UserManager initialized with {len(self._users)} users")
        return True
    
    def _load_default_users(self):
        \"\"\"Tạo users mặc định\"\"\"
        from ..services.auth_service import AuthService
        auth = AuthService()
        
        # Admin user
        admin = User(
            id=1,
            username="admin",
            email="admin@sda.com",
            password_hash=auth.hash_password("Admin@2024"),
            full_name="System Administrator",
            roles=["admin"],
            is_active=True,
            is_verified=True
        )
        self._users["admin"] = admin
    
    def create_user(self, user_data: Dict[str, Any]) -> Optional[User]:
        \"\"\"Tạo người dùng mới\"\"\"
        try:
            username = user_data.get('username')
            if username in self._users:
                return None
            
            from ..services.auth_service import AuthService
            auth = AuthService()
            
            user = User(
                id=len(self._users) + 1,
                username=username,
                email=user_data.get('email'),
                password_hash=auth.hash_password(user_data.get('password')),
                full_name=user_data.get('full_name'),
                roles=user_data.get('roles', ['viewer']),
                groups=user_data.get('groups', []),
                is_active=user_data.get('is_active', True),
                is_verified=user_data.get('is_verified', False),
                language=user_data.get('language', 'vi'),
                preferences=user_data.get('preferences', {})
            )
            
            self._users[username] = user
            self.logger.info(f"User created: {username}")
            return user
            
        except Exception as e:
            self.logger.error(f"Failed to create user: {e}")
            return None
    
    def get_user(self, username: str) -> Optional[User]:
        \"\"\"Lấy thông tin user\"\"\"
        return self._users.get(username)
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        \"\"\"Lấy user theo email\"\"\"
        for user in self._users.values():
            if user.email == email:
                return user
        return None
    
    def get_all_users(self) -> List[User]:
        \"\"\"Lấy tất cả user\"\"\"
        return list(self._users.values())
    
    def update_user(self, username: str, data: Dict) -> bool:
        \"\"\"Cập nhật user\"\"\"
        if username not in self._users:
            return False
        
        user = self._users[username]
        for key, value in data.items():
            if hasattr(user, key) and key not in ['id', 'username', 'password_hash']:
                setattr(user, key, value)
        
        user.updated_at = datetime.now()
        self.logger.info(f"User updated: {username}")
        return True
    
    def delete_user(self, username: str) -> bool:
        \"\"\"Xóa user\"\"\"
        if username in self._users:
            del self._users[username]
            self.logger.info(f"User deleted: {username}")
            return True
        return False
    
    def activate_user(self, username: str) -> bool:
        \"\"\"Kích hoạt user\"\"\"
        return self.update_user(username, {'is_active': True})
    
    def deactivate_user(self, username: str) -> bool:
        \"\"\"Vô hiệu hóa user\"\"\"
        return self.update_user(username, {'is_active': False})
    
    def lock_user(self, username: str) -> bool:
        \"\"\"Khóa user\"\"\"
        return self.update_user(username, {'is_locked': True, 'locked_until': datetime.now()})
    
    def unlock_user(self, username: str) -> bool:
        \"\"\"Mở khóa user\"\"\"
        return self.update_user(username, {'is_locked': False, 'locked_until': None})
    
    def add_role(self, username: str, role: str) -> bool:
        \"\"\"Thêm vai trò\"\"\"
        if username not in self._users:
            return False
        
        user = self._users[username]
        if role not in user.roles:
            user.roles.append(role)
            self.logger.info(f"Role {role} added to user {username}")
            return True
        return False
    
    def remove_role(self, username: str, role: str) -> bool:
        \"\"\"Xóa vai trò\"\"\"
        if username not in self._users:
            return False
        
        user = self._users[username]
        if role in user.roles and len(user.roles) > 1:
            user.roles.remove(role)
            self.logger.info(f"Role {role} removed from user {username}")
            return True
        return False
    
    def get_users_by_role(self, role: str) -> List[User]:
        \"\"\"Lấy users theo vai trò\"\"\"
        return [u for u in self._users.values() if role in u.roles]
    
    def get_users_by_group(self, group: str) -> List[User]:
        \"\"\"Lấy users theo nhóm\"\"\"
        return [u for u in self._users.values() if group in u.groups]
    
    def search_users(self, query: str) -> List[User]:
        \"\"\"Tìm kiếm users\"\"\"
        query = query.lower()
        results = []
        for user in self._users.values():
            if (query in user.username.lower() or 
                query in user.email.lower() or 
                (user.full_name and query in user.full_name.lower())):
                results.append(user)
        return results
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._users)
        active = sum(1 for u in self._users.values() if u.is_active)
        verified = sum(1 for u in self._users.values() if u.is_verified)
        locked = sum(1 for u in self._users.values() if u.is_locked)
        
        role_counts = {}
        for user in self._users.values():
            for role in user.roles:
                role_counts[role] = role_counts.get(role, 0) + 1
        
        return {
            'total_users': total,
            'active_users': active,
            'verified_users': verified,
            'locked_users': locked,
            'role_counts': role_counts
        }
