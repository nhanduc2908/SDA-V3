\"\"\"
AUTHORIZER - Phan quyen nguoi dung
\"\"\"

from typing import List, Dict, Optional
import logging


class Authorizer:
    \"\"\"Phân quyền người dùng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._permissions = {}
        self._roles = {
            'admin': ['*'],
            'user': ['read', 'write'],
            'viewer': ['read'],
            'guest': []
        }
    
    def has_permission(self, user_role: str, permission: str) -> bool:
        \"\"\"Kiểm tra quyền\"\"\"
        role_perms = self._roles.get(user_role, [])
        
        if '*' in role_perms:
            return True
        
        return permission in role_perms
    
    def check_access(self, user_role: str, resource: str, action: str) -> bool:
        \"\"\"Kiểm tra truy cập\"\"\"
        permission = f"{action}:{resource}"
        return self.has_permission(user_role, permission)
    
    def get_permissions(self, user_role: str) -> List[str]:
        \"\"\"Lấy danh sách quyền\"\"\"
        return self._roles.get(user_role, [])
    
    def add_role(self, role: str, permissions: List[str]):
        \"\"\"Thêm vai trò\"\"\"
        self._roles[role] = permissions
        self.logger.info(f"Role added: {role}")
    
    def get_roles(self) -> List[str]:
        \"\"\"Lấy danh sách vai trò\"\"\"
        return list(self._roles.keys())
