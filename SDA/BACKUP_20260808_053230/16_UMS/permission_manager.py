\"\"\"
PERMISSION MANAGER - Quan ly quyen
\"\"\"

from typing import List, Dict, Optional
import logging
from ..models.permission import Permission


class PermissionManager:
    \"\"\"Quản lý quyền\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._permissions = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_permissions()
        self._initialized = True
        self.logger.info(f"PermissionManager initialized with {len(self._permissions)} permissions")
        return True
    
    def _load_default_permissions(self):
        \"\"\"Tạo permissions mặc định\"\"\"
        resources = ['user', 'group', 'role', 'content', 'document', 'report', 'system', 'api', 'dashboard']
        actions = ['read', 'write', 'delete', 'execute', 'manage', 'publish', 'review']
        
        for resource in resources:
            for action in actions:
                perm = Permission(
                    name=f"{resource}_{action}",
                    resource=resource,
                    action=action,
                    description=f"{action} {resource}"
                )
                self._permissions[perm.name] = perm
        
        # Thêm wildcard
        wildcard = Permission(
            name="all",
            resource="*",
            action="*",
            description="Tất cả quyền"
        )
        self._permissions['*'] = wildcard
    
    def get_permission(self, name: str) -> Optional[Permission]:
        \"\"\"Lấy quyền\"\"\"
        return self._permissions.get(name)
    
    def get_all_permissions(self) -> List[Permission]:
        \"\"\"Lấy tất cả quyền\"\"\"
        return list(self._permissions.values())
    
    def get_permissions_by_resource(self, resource: str) -> List[Permission]:
        \"\"\"Lấy quyền theo resource\"\"\"
        return [p for p in self._permissions.values() if p.resource == resource]
    
    def check_permission(self, user_permissions: List[str], required: str) -> bool:
        \"\"\"Kiểm tra quyền\"\"\"
        if '*' in user_permissions:
            return True
        return required in user_permissions
    
    def add_permission(self, permission: Permission) -> bool:
        \"\"\"Thêm quyền\"\"\"
        if permission.name in self._permissions:
            return False
        self._permissions[permission.name] = permission
        self.logger.info(f"Permission added: {permission.name}")
        return True
