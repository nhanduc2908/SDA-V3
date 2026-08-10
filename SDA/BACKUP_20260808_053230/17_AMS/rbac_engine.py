\"\"\"
RBAC ENGINE - Engine quan ly phan quyen theo vai tro
\"\"\"

from typing import List, Dict, Optional, Any, Tuple
import logging
from datetime import datetime


class RBACEngine:
    \"\"\"Engine RBAC - Role-Based Access Control\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._roles = {}
        self._permissions = {}
        self._resources = {}
        self._actions = {}
        self._policies = {}
        self._rules = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo RBAC Engine\"\"\"
        self._load_default_resources()
        self._load_default_actions()
        self._load_default_policies()
        self._initialized = True
        self.logger.info("RBAC Engine initialized")
        return True
    
    def _load_default_resources(self):
        \"\"\"Tạo resources mặc định\"\"\"
        default_resources = [
            {'name': 'user', 'display_name': 'Người dùng', 'resource_type': 'system'},
            {'name': 'group', 'display_name': 'Nhóm', 'resource_type': 'system'},
            {'name': 'role', 'display_name': 'Vai trò', 'resource_type': 'system'},
            {'name': 'document', 'display_name': 'Tài liệu', 'resource_type': 'content'},
            {'name': 'project', 'display_name': 'Dự án', 'resource_type': 'content'},
            {'name': 'report', 'display_name': 'Báo cáo', 'resource_type': 'content'},
            {'name': 'system', 'display_name': 'Hệ thống', 'resource_type': 'system'},
            {'name': 'api', 'display_name': 'API', 'resource_type': 'api'},
            {'name': 'dashboard', 'display_name': 'Dashboard', 'resource_type': 'system'},
        ]
        
        for res in default_resources:
            self._resources[res['name']] = res
    
    def _load_default_actions(self):
        \"\"\"Tạo actions mặc định\"\"\"
        default_actions = [
            {'name': 'read', 'display_name': 'Xem', 'action_type': 'read'},
            {'name': 'write', 'display_name': 'Ghi', 'action_type': 'write'},
            {'name': 'delete', 'display_name': 'Xóa', 'action_type': 'delete', 'is_destructive': True},
            {'name': 'manage', 'display_name': 'Quản lý', 'action_type': 'manage'},
            {'name': 'execute', 'display_name': 'Thực thi', 'action_type': 'execute'},
            {'name': 'publish', 'display_name': 'Xuất bản', 'action_type': 'publish'},
            {'name': 'review', 'display_name': 'Duyệt', 'action_type': 'review'},
        ]
        
        for action in default_actions:
            self._actions[action['name']] = action
    
    def _load_default_policies(self):
        \"\"\"Tạo policies mặc định\"\"\"
        # Admin policy
        admin_policy = {
            'name': 'admin_policy',
            'description': 'Chính sách cho Admin',
            'effect': 'allow',
            'priority': 100,
            'rules': [
                {'resource': '*', 'action': '*', 'roles': ['admin']}
            ]
        }
        
        # Manager policy
        manager_policy = {
            'name': 'manager_policy',
            'description': 'Chính sách cho Manager',
            'effect': 'allow',
            'priority': 80,
            'rules': [
                {'resource': 'user', 'action': 'read', 'roles': ['manager']},
                {'resource': 'user', 'action': 'write', 'roles': ['manager']},
                {'resource': 'group', 'action': '*', 'roles': ['manager']},
                {'resource': 'report', 'action': 'read', 'roles': ['manager']},
            ]
        }
        
        # Editor policy
        editor_policy = {
            'name': 'editor_policy',
            'description': 'Chính sách cho Editor',
            'effect': 'allow',
            'priority': 60,
            'rules': [
                {'resource': 'document', 'action': 'read', 'roles': ['editor']},
                {'resource': 'document', 'action': 'write', 'roles': ['editor']},
                {'resource': 'document', 'action': 'publish', 'roles': ['editor']},
            ]
        }
        
        # Viewer policy
        viewer_policy = {
            'name': 'viewer_policy',
            'description': 'Chính sách cho Viewer',
            'effect': 'allow',
            'priority': 40,
            'rules': [
                {'resource': 'document', 'action': 'read', 'roles': ['viewer']},
                {'resource': 'report', 'action': 'read', 'roles': ['viewer']},
                {'resource': 'dashboard', 'action': 'read', 'roles': ['viewer']},
            ]
        }
        
        # Guest policy
        guest_policy = {
            'name': 'guest_policy',
            'description': 'Chính sách cho Guest',
            'effect': 'allow',
            'priority': 20,
            'rules': [
                {'resource': 'public', 'action': 'read', 'roles': ['guest']},
            ]
        }
        
        self._policies = {
            'admin_policy': admin_policy,
            'manager_policy': manager_policy,
            'editor_policy': editor_policy,
            'viewer_policy': viewer_policy,
            'guest_policy': guest_policy
        }
    
    def check_access(self, role: str, resource: str, action: str) -> Tuple[bool, str]:
        \"\"\"Kiểm tra truy cập\"\"\"
        # Kiểm tra từng policy
        for policy_name, policy in sorted(self._policies.items(), key=lambda x: x[1]['priority'], reverse=True):
            if not policy.get('is_active', True):
                continue
            
            rules = policy.get('rules', [])
            for rule in rules:
                # Kiểm tra role
                rule_roles = rule.get('roles', [])
                if role not in rule_roles and '*' not in rule_roles:
                    continue
                
                # Kiểm tra resource
                rule_resources = rule.get('resource', [])
                if isinstance(rule_resources, str):
                    rule_resources = [rule_resources]
                
                if resource not in rule_resources and '*' not in rule_resources:
                    continue
                
                # Kiểm tra action
                rule_actions = rule.get('action', [])
                if isinstance(rule_actions, str):
                    rule_actions = [rule_actions]
                
                if action not in rule_actions and '*' not in rule_actions:
                    continue
                
                # Nếu tìm thấy rule
                effect = rule.get('effect', policy.get('effect', 'allow'))
                
                if effect == 'allow':
                    self.logger.info(f"Access allowed: {role} -> {resource}:{action}")
                    return True, "allowed"
                else:
                    self.logger.warning(f"Access denied: {role} -> {resource}:{action}")
                    return False, "denied by rule"
        
        # Mặc định deny
        self.logger.warning(f"Access denied (default): {role} -> {resource}:{action}")
        return False, "default deny"
    
    def check_bulk_access(self, role: str, accesses: List[Dict]) -> List[Dict]:
        \"\"\"Kiểm tra nhiều truy cập\"\"\"
        results = []
        for access in accesses:
            resource = access.get('resource')
            action = access.get('action')
            allowed, reason = self.check_access(role, resource, action)
            results.append({
                'resource': resource,
                'action': action,
                'allowed': allowed,
                'reason': reason
            })
        return results
    
    def get_role_permissions(self, role: str) -> List[Dict]:
        \"\"\"Lấy danh sách quyền của role\"\"\"
        permissions = []
        
        for policy in self._policies.values():
            if not policy.get('is_active', True):
                continue
            
            rules = policy.get('rules', [])
            for rule in rules:
                rule_roles = rule.get('roles', [])
                if role not in rule_roles and '*' not in rule_roles:
                    continue
                
                resources = rule.get('resource', [])
                if isinstance(resources, str):
                    resources = [resources]
                
                actions = rule.get('action', [])
                if isinstance(actions, str):
                    actions = [actions]
                
                for resource in resources:
                    for action in actions:
                        permissions.append({
                            'resource': resource,
                            'action': action,
                            'effect': rule.get('effect', 'allow')
                        })
        
        return permissions
    
    def get_user_permissions(self, roles: List[str]) -> List[Dict]:
        \"\"\"Lấy danh sách quyền của user\"\"\"
        all_permissions = []
        for role in roles:
            permissions = self.get_role_permissions(role)
            all_permissions.extend(permissions)
        return all_permissions
    
    def add_policy(self, policy: Dict) -> bool:
        \"\"\"Thêm policy\"\"\"
        name = policy.get('name')
        if not name or name in self._policies:
            return False
        
        self._policies[name] = policy
        self.logger.info(f"Policy added: {name}")
        return True
    
    def update_policy(self, name: str, data: Dict) -> bool:
        \"\"\"Cập nhật policy\"\"\"
        if name not in self._policies:
            return False
        
        self._policies[name].update(data)
        self.logger.info(f"Policy updated: {name}")
        return True
    
    def delete_policy(self, name: str) -> bool:
        \"\"\"Xóa policy\"\"\"
        if name in self._policies:
            del self._policies[name]
            self.logger.info(f"Policy deleted: {name}")
            return True
        return False
    
    def get_policies(self) -> Dict:
        \"\"\"Lấy tất cả policies\"\"\"
        return self._policies
    
    def get_resources(self) -> Dict:
        \"\"\"Lấy tất cả resources\"\"\"
        return self._resources
    
    def get_actions(self) -> Dict:
        \"\"\"Lấy tất cả actions\"\"\"
        return self._actions
