\"\"\"
ACCESS CONTROL - Kiem soat truy cap
\"\"\"

from typing import Dict, Any, Optional, List
import logging
from ..models.access_rule import AccessRule


class AccessControl:
    \"\"\"Kiểm soát truy cập\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._rules = []
        self._cache = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_rules()
        self._initialized = True
        self.logger.info("AccessControl initialized")
        return True
    
    def _load_default_rules(self):
        \"\"\"Tạo rules mặc định\"\"\"
        default_rules = [
            {
                'name': 'admin_full_access',
                'roles': ['admin'],
                'resources': ['*'],
                'actions': ['*'],
                'effect': 'allow'
            },
            {
                'name': 'super_user_access',
                'roles': ['super_user'],
                'resources': ['user', 'group', 'role', 'system'],
                'actions': ['read', 'write', 'manage'],
                'effect': 'allow'
            },
            {
                'name': 'manager_access',
                'roles': ['manager'],
                'resources': ['user', 'group', 'report'],
                'actions': ['read', 'write'],
                'effect': 'allow'
            },
            {
                'name': 'editor_access',
                'roles': ['editor'],
                'resources': ['document', 'content'],
                'actions': ['read', 'write', 'publish'],
                'effect': 'allow'
            },
            {
                'name': 'author_access',
                'roles': ['author'],
                'resources': ['document'],
                'actions': ['read', 'write'],
                'effect': 'allow'
            },
            {
                'name': 'viewer_access',
                'roles': ['viewer'],
                'resources': ['document', 'dashboard'],
                'actions': ['read'],
                'effect': 'allow'
            }
        ]
        
        for rule_data in default_rules:
            rule = AccessRule(**rule_data)
            self._rules.append(rule)
    
    def check(self, user_roles: List[str], resource: str, action: str) -> bool:
        \"\"\"Kiểm tra truy cập\"\"\"
        # Kiểm tra cache
        cache_key = f"{','.join(sorted(user_roles))}:{resource}:{action}"
        if cache_key in self._cache:
            return self._cache[cache_key]
        
        # Kiểm tra từng rule
        for rule in sorted(self._rules, key=lambda r: r.priority, reverse=True):
            if not rule.is_active:
                continue
            
            # Kiểm tra roles
            if rule.roles and '*' not in rule.roles:
                if not any(r in rule.roles for r in user_roles):
                    continue
            
            # Kiểm tra resources
            if rule.resources and '*' not in rule.resources:
                if resource not in rule.resources:
                    continue
            
            # Kiểm tra actions
            if rule.actions and '*' not in rule.actions:
                if action not in rule.actions:
                    continue
            
            # Nếu tìm thấy rule
            result = rule.effect == 'allow'
            self._cache[cache_key] = result
            return result
        
        # Mặc định deny
        self._cache[cache_key] = False
        return False
    
    def add_rule(self, rule: AccessRule) -> bool:
        \"\"\"Thêm rule\"\"\"
        self._rules.append(rule)
        self._cache.clear()
        self.logger.info(f"Rule added: {rule.name}")
        return True
    
    def remove_rule(self, rule_name: str) -> bool:
        \"\"\"Xóa rule\"\"\"
        for i, rule in enumerate(self._rules):
            if rule.name == rule_name:
                self._rules.pop(i)
                self._cache.clear()
                self.logger.info(f"Rule removed: {rule_name}")
                return True
        return False
    
    def get_rules(self) -> List[AccessRule]:
        \"\"\"Lấy tất cả rules\"\"\"
        return self._rules
    
    def clear_cache(self):
        \"\"\"Xóa cache\"\"\"
        self._cache.clear()
        self.logger.info("Access cache cleared")
