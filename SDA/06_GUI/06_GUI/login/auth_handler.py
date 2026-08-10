import hashlib
from datetime import datetime
from .role_permissions import RolePermissions

class AuthHandler:
    def __init__(self):
        self.users = self.load_users()
        self.failed_attempts = {}
    
    def load_users(self):
        return {
            'admin': {
                'password': self.hash_password('admin123'),
                'role': 'super_admin',
                'full_name': 'Administrator',
                'email': 'admin@system.com'
            },
            'system': {
                'password': self.hash_password('system123'),
                'role': 'system_admin',
                'full_name': 'System Admin',
                'email': 'system@system.com'
            },
            'security': {
                'password': self.hash_password('security123'),
                'role': 'security_admin',
                'full_name': 'Security Admin',
                'email': 'security@system.com'
            },
            'dba': {
                'password': self.hash_password('dba123'),
                'role': 'dba',
                'full_name': 'Database Admin',
                'email': 'dba@system.com'
            },
            'ops': {
                'password': self.hash_password('ops123'),
                'role': 'operations_manager',
                'full_name': 'Operations Manager',
                'email': 'ops@system.com'
            },
            'leader': {
                'password': self.hash_password('leader123'),
                'role': 'team_leader',
                'full_name': 'Team Leader',
                'email': 'leader@system.com'
            },
            'analyst': {
                'password': self.hash_password('analyst123'),
                'role': 'analyst',
                'full_name': 'Data Analyst',
                'email': 'analyst@system.com'
            },
            'operator': {
                'password': self.hash_password('operator123'),
                'role': 'operator',
                'full_name': 'Operator',
                'email': 'operator@system.com'
            },
            'user': {
                'password': self.hash_password('user123'),
                'role': 'user',
                'full_name': 'Normal User',
                'email': 'user@system.com'
            },
            'guest': {
                'password': self.hash_password('guest123'),
                'role': 'guest',
                'full_name': 'Guest User',
                'email': 'guest@system.com'
            }
        }
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def authenticate(self, username, password):
        if username in self.failed_attempts:
            if self.failed_attempts[username]['count'] >= 5:
                elapsed = (datetime.now() - self.failed_attempts[username]['time']).seconds
                if elapsed < 300:
                    return None
                else:
                    del self.failed_attempts[username]
        
        if username in self.users:
            user = self.users[username]
            if user['password'] == self.hash_password(password):
                if username in self.failed_attempts:
                    del self.failed_attempts[username]
                return {
                    'username': username,
                    'role': user['role'],
                    'full_name': user['full_name'],
                    'email': user.get('email', ''),
                    'permissions': RolePermissions.get_permissions(user['role']),
                    'level': RolePermissions.get_level(user['role'])
                }
        
        if username not in self.failed_attempts:
            self.failed_attempts[username] = {'count': 1, 'time': datetime.now()}
        else:
            self.failed_attempts[username]['count'] += 1
            self.failed_attempts[username]['time'] = datetime.now()
        
        return None
