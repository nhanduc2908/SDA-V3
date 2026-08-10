class RolePermissions:
    ROLES = {
        'super_admin': {
            'level': 10,
            'permissions': [
                'manage_users', 'manage_roles', 'system_settings',
                'view_all_logs', 'backup_restore', 'configure_system',
                'delete_data', 'manage_security'
            ],
            'dashboard': 'super_admin',
            'color': '#e74c3c'
        },
        'system_admin': {
            'level': 9,
            'permissions': [
                'system_config', 'service_management', 'view_system_logs',
                'manage_system', 'monitor_performance'
            ],
            'dashboard': 'system_admin',
            'color': '#3498db'
        },
        'security_admin': {
            'level': 8,
            'permissions': [
                'security_settings', 'view_audit_logs', 'manage_firewall',
                'manage_encryption', 'view_security_events'
            ],
            'dashboard': 'security_admin',
            'color': '#e67e22'
        },
        'dba': {
            'level': 7,
            'permissions': [
                'database_management', 'run_queries', 'backup_db',
                'restore_db', 'optimize_db', 'view_db_stats'
            ],
            'dashboard': 'dba',
            'color': '#9b59b6'
        },
        'operations_manager': {
            'level': 6,
            'permissions': [
                'approve_operations', 'manage_teams', 'view_reports',
                'view_operations', 'assign_tasks'
            ],
            'dashboard': 'operations_manager',
            'color': '#2ecc71'
        },
        'team_leader': {
            'level': 5,
            'permissions': [
                'manage_team', 'assign_tasks', 'evaluate_members',
                'view_team_performance', 'create_tasks'
            ],
            'dashboard': 'team_leader',
            'color': '#1abc9c'
        },
        'analyst': {
            'level': 4,
            'permissions': [
                'view_data', 'generate_reports', 'export_data',
                'create_charts', 'analyze_data'
            ],
            'dashboard': 'analyst',
            'color': '#3498db'
        },
        'operator': {
            'level': 3,
            'permissions': [
                'daily_operations', 'data_entry', 'view_tasks',
                'update_status', 'submit_requests'
            ],
            'dashboard': 'operator',
            'color': '#f39c12'
        },
        'user': {
            'level': 2,
            'permissions': [
                'basic_access', 'view_profile', 'update_profile',
                'view_notifications'
            ],
            'dashboard': 'user',
            'color': '#95a5a6'
        },
        'guest': {
            'level': 1,
            'permissions': [
                'read_only', 'view_public_info'
            ],
            'dashboard': 'guest',
            'color': '#bdc3c7'
        }
    }
    
    @classmethod
    def get_permissions(cls, role):
        return cls.ROLES.get(role, {}).get('permissions', [])
    
    @classmethod
    def has_permission(cls, role, permission):
        return permission in cls.get_permissions(role)
    
    @classmethod
    def get_level(cls, role):
        return cls.ROLES.get(role, {}).get('level', 0)
    
    @classmethod
    def get_color(cls, role):
        return cls.ROLES.get(role, {}).get('color', '#95a5a6')
    
    @classmethod
    def get_dashboard(cls, role):
        return cls.ROLES.get(role, {}).get('dashboard', 'guest')
    
    @classmethod
    def get_all_roles(cls):
        return list(cls.ROLES.keys())
