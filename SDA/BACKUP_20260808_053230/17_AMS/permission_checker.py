\"\"\"
PERMISSION CHECKER - Kiem tra quyen
\"\"\"

from typing import List, Dict, Any, Optional
import logging


class PermissionChecker:
    \"\"\"Kiểm tra quyền\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._permission_cache = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("PermissionChecker initialized")
        return True
    
    def has_permission(self, user_permissions: List[str], required_permission: str) -> bool:
        \"\"\"Kiểm tra quyền\"\"\"
        # Nếu có wildcard
        if '*' in user_permissions:
            return True
        
        # Kiểm tra permission cụ thể
        if required_permission in user_permissions:
            return True
        
        # Kiểm tra parent permission
        # Ví dụ: user:write -> user:* hoặc *:write
        parts = required_permission.split(':')
        if len(parts) == 2:
            resource, action = parts
            if f"{resource}:*" in user_permissions:
                return True
            if f"*:{action}" in user_permissions:
                return True
        
        return False
    
    def has_all_permissions(self, user_permissions: List[str], required_permissions: List[str]) -> bool:
        \"\"\"Kiểm tra tất cả quyền\"\"\"
        for perm in required_permissions:
            if not self.has_permission(user_permissions, perm):
                return False
        return True
    
    def has_any_permission(self, user_permissions: List[str], required_permissions: List[str]) -> bool:
        \"\"\"Kiểm tra bất kỳ quyền nào\"\"\"
        for perm in required_permissions:
            if self.has_permission(user_permissions, perm):
                return True
        return False
    
    def filter_allowed_resources(self, user_permissions: List[str], resources: List[Dict]) -> List[Dict]:
        \"\"\"Lọc resources được phép\"\"\"
        allowed = []
        for resource in resources:
            resource_name = resource.get('name')
            if self.has_permission(user_permissions, f"read:{resource_name}"):
                allowed.append(resource)
        return allowed
    
    def get_permissions_summary(self, user_permissions: List[str]) -> Dict[str, Any]:
        \"\"\"Lấy tóm tắt quyền\"\"\"
        resources = set()
        actions = set()
        
        for perm in user_permissions:
            if perm == '*':
                return {'resources': ['*'], 'actions': ['*']}
            
            parts = perm.split(':')
            if len(parts) == 2:
                resource, action = parts
                if resource != '*':
                    resources.add(resource)
                if action != '*':
                    actions.add(action)
        
        return {
            'resources': list(resources),
            'actions': list(actions),
            'permissions': user_permissions
        }
