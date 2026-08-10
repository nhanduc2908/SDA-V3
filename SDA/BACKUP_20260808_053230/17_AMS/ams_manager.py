\"\"\"
AMS MANAGER - Quan ly AMS chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from ..utils.singleton import Singleton


class AMSManager(metaclass=Singleton):
    \"\"\"Quản lý AMS tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self.rbac_engine = None
        self.access_control = None
        self.permission_checker = None
        self.role_assigner = None
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo AMS\"\"\"
        try:
            from .rbac_engine import RBACEngine
            from .access_control import AccessControl
            from .permission_checker import PermissionChecker
            from .role_assigner import RoleAssigner
            
            self.rbac_engine = RBACEngine()
            self.access_control = AccessControl()
            self.permission_checker = PermissionChecker()
            self.role_assigner = RoleAssigner()
            
            self.rbac_engine.initialize()
            self.access_control.initialize()
            self.permission_checker.initialize()
            self.role_assigner.initialize()
            
            self._initialized = True
            self.logger.info("AMS Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize AMS: {e}")
            return False
    
    def check_access(self, username: str, resource: str, action: str) -> bool:
        \"\"\"Kiểm tra truy cập\"\"\"
        if not self._initialized:
            return False
        
        roles = self.role_assigner.get_user_roles(username)
        return self.access_control.check(roles, resource, action)
    
    def get_user_roles(self, username: str) -> List[str]:
        \"\"\"Lấy vai trò của user\"\"\"
        return self.role_assigner.get_user_roles(username)
    
    def get_user_permissions(self, username: str) -> List[str]:
        \"\"\"Lấy quyền của user\"\"\"
        roles = self.get_user_roles(username)
        permissions = []
        
        for role in roles:
            role_perms = self.rbac_engine.get_role_permissions(role)
            for perm in role_perms:
                if perm['effect'] == 'allow':
                    permissions.append(f"{perm['action']}:{perm['resource']}")
        
        return list(set(permissions))
    
    def has_permission(self, username: str, required_permission: str) -> bool:
        \"\"\"Kiểm tra quyền\"\"\"
        permissions = self.get_user_permissions(username)
        return self.permission_checker.has_permission(permissions, required_permission)
    
    def assign_role(self, username: str, role: str) -> bool:
        \"\"\"Gán vai trò\"\"\"
        return self.role_assigner.assign_role(username, role)
    
    def unassign_role(self, username: str, role: str) -> bool:
        \"\"\"Hủy gán vai trò\"\"\"
        return self.role_assigner.unassign_role(username, role)
    
    def get_status(self) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái\"\"\"
        return {
            'initialized': self._initialized,
            'roles': list(self.role_assigner.get_roles().keys()),
            'resources': list(self.rbac_engine.get_resources().keys()),
            'actions': list(self.rbac_engine.get_actions().keys()),
            'policies': list(self.rbac_engine.get_policies().keys())
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'ams_manager': self._initialized,
            'rbac_engine': self.rbac_engine is not None,
            'access_control': self.access_control is not None,
            'permission_checker': self.permission_checker is not None,
            'role_assigner': self.role_assigner is not None
        }
