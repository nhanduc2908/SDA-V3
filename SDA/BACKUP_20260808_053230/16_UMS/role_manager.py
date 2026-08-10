\"\"\"
ROLE MANAGER - Quan ly vai tro (10 roles)
\"\"\"

from typing import List, Dict, Optional
import logging
from ..models.role import Role, RoleType, get_role, get_all_roles, get_roles_by_priority, ROLE_DEFINITIONS


class RoleManager:
    \"\"\"Quản lý vai trò\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._roles = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo roles\"\"\"
        for role in get_all_roles():
            self._roles[role.name] = role
        self._initialized = True
        self.logger.info(f"RoleManager initialized with {len(self._roles)} roles")
        return True
    
    def get_role(self, name: str) -> Optional[Role]:
        \"\"\"Lấy vai trò\"\"\"
        return self._roles.get(name)
    
    def get_all_roles(self) -> List[Role]:
        \"\"\"Lấy tất cả vai trò\"\"\"
        return list(self._roles.values())
    
    def get_roles_by_priority(self) -> List[Role]:
        \"\"\"Lấy vai trò theo ưu tiên\"\"\"
        return sorted(self._roles.values(), key=lambda r: r.priority)
    
    def get_roles_by_user(self, user_roles: List[str]) -> List[Role]:
        \"\"\"Lấy vai trò của user\"\"\"
        return [self.get_role(r) for r in user_roles if self.get_role(r)]
    
    def get_highest_role(self, user_roles: List[str]) -> Optional[Role]:
        \"\"\"Lấy vai trò cao nhất\"\"\"
        roles = self.get_roles_by_user(user_roles)
        if not roles:
            return None
        return min(roles, key=lambda r: r.priority)
    
    def has_permission(self, user_roles: List[str], permission: str) -> bool:
        \"\"\"Kiểm tra quyền\"\"\"
        roles = self.get_roles_by_user(user_roles)
        for role in roles:
            if '*' in role.permissions:
                return True
            if permission in role.permissions:
                return True
        return False
    
    def get_permissions(self, user_roles: List[str]) -> List[str]:
        \"\"\"Lấy tất cả quyền\"\"\"
        permissions = set()
        roles = self.get_roles_by_user(user_roles)
        for role in roles:
            permissions.update(role.permissions)
        return list(permissions)
    
    def get_role_names(self) -> List[str]:
        \"\"\"Lấy danh sách tên vai trò\"\"\"
        return list(self._roles.keys())
    
    def get_role_display_names(self) -> Dict[str, str]:
        \"\"\"Lấy tên hiển thị\"\"\"
        return {name: role.display_name for name, role in self._roles.items()}
    
    def get_role_definitions(self) -> Dict:
        \"\"\"Lấy định nghĩa vai trò\"\"\"
        return ROLE_DEFINITIONS
    
    def add_role(self, role: Role) -> bool:
        \"\"\"Thêm vai trò mới\"\"\"
        if role.name in self._roles:
            return False
        self._roles[role.name] = role
        self.logger.info(f"Role added: {role.name}")
        return True
    
    def update_role(self, role_name: str, data: Dict) -> bool:
        \"\"\"Cập nhật vai trò\"\"\"
        if role_name not in self._roles:
            return False
        
        role = self._roles[role_name]
        for key, value in data.items():
            if hasattr(role, key):
                setattr(role, key, value)
        
        self.logger.info(f"Role updated: {role_name}")
        return True
    
    def delete_role(self, role_name: str) -> bool:
        \"\"\"Xóa vai trò\"\"\"
        if role_name in self._roles:
            if self._roles[role_name].is_system_role:
                return False
            del self._roles[role_name]
            self.logger.info(f"Role deleted: {role_name}")
            return True
        return False
