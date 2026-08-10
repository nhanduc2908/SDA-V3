\"\"\"
ROLE ASSIGNER - Gan vai tro
\"\"\"

from typing import List, Dict, Optional
import logging


class RoleAssigner:
    \"\"\"Gán vai trò cho người dùng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._assignments = {}
        self._roles = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_roles()
        self._initialized = True
        self.logger.info("RoleAssigner initialized")
        return True
    
    def _load_default_roles(self):
        \"\"\"Tạo roles mặc định\"\"\"
        default_roles = {
            'admin': {'priority': 100, 'is_system': True},
            'super_user': {'priority': 90, 'is_system': True},
            'manager': {'priority': 80, 'is_system': True},
            'editor': {'priority': 70, 'is_system': False},
            'author': {'priority': 60, 'is_system': False},
            'reviewer': {'priority': 50, 'is_system': False},
            'contributor': {'priority': 40, 'is_system': False},
            'viewer': {'priority': 30, 'is_system': False},
            'guest': {'priority': 20, 'is_system': False},
            'api': {'priority': 10, 'is_system': True}
        }
        self._roles = default_roles
    
    def assign_role(self, username: str, role: str) -> bool:
        \"\"\"Gán vai trò\"\"\"
        if role not in self._roles:
            return False
        
        if username not in self._assignments:
            self._assignments[username] = []
        
        if role not in self._assignments[username]:
            self._assignments[username].append(role)
            self.logger.info(f"Role {role} assigned to {username}")
            return True
        return False
    
    def unassign_role(self, username: str, role: str) -> bool:
        \"\"\"Hủy gán vai trò\"\"\"
        if username not in self._assignments:
            return False
        
        if role in self._assignments[username]:
            self._assignments[username].remove(role)
            self.logger.info(f"Role {role} unassigned from {username}")
            return True
        return False
    
    def get_user_roles(self, username: str) -> List[str]:
        \"\"\"Lấy vai trò của user\"\"\"
        return self._assignments.get(username, [])
    
    def get_users_by_role(self, role: str) -> List[str]:
        \"\"\"Lấy users theo vai trò\"\"\"
        users = []
        for username, roles in self._assignments.items():
            if role in roles:
                users.append(username)
        return users
    
    def get_role_priority(self, role: str) -> int:
        \"\"\"Lấy độ ưu tiên của vai trò\"\"\"
        return self._roles.get(role, {}).get('priority', 0)
    
    def get_highest_role(self, username: str) -> Optional[str]:
        \"\"\"Lấy vai trò cao nhất\"\"\"
        roles = self.get_user_roles(username)
        if not roles:
            return None
        
        return max(roles, key=lambda r: self.get_role_priority(r))
    
    def get_roles(self) -> Dict:
        \"\"\"Lấy tất cả roles\"\"\"
        return self._roles
    
    def add_role(self, role: str, priority: int = 0, is_system: bool = False) -> bool:
        \"\"\"Thêm vai trò\"\"\"
        if role in self._roles:
            return False
        
        self._roles[role] = {
            'priority': priority,
            'is_system': is_system
        }
        self.logger.info(f"Role added: {role}")
        return True
    
    def remove_role(self, role: str) -> bool:
        \"\"\"Xóa vai trò\"\"\"
        if role in self._roles and not self._roles[role].get('is_system', False):
            del self._roles[role]
            self.logger.info(f"Role removed: {role}")
            return True
        return False
