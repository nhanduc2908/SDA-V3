class RolePermissions:
    ROLES = {
        'super_admin': {
            'level': 10,
            'permissions': ['manage_users', 'manage_roles', 'system_settings', 'view_all_logs', 'backup_restore'],
            'dashboard': 'super_admin'
        },
        'system_admin': {
            'level': 9,
            'permissions': ['system_config', 'service_management', 'view_system_logs'],
            'dashboard': 'system_admin'
        },
        'security_admin': {
            'level': 8,
            'permissions': ['security_settings', 'view_audit_logs', 'manage_firewall'],
            'dashboard': 'security_admin'
        },
        'dba': {
            'level': 7,
            'permissions': ['database_management', 'run_queries', 'backup_db'],
            'dashboard': 'dba'
        },
        'operations_manager': {
            'level': 6,
            'permissions': ['approve_operations', 'manage_teams', 'view_reports'],
            'dashboard': 'operations_manager'
        },
        'team_leader': {
            'level': 5,
            'permissions': ['manage_team', 'assign_tasks', 'evaluate_members'],
            'dashboard': 'team_leader'
        },
        'analyst': {
            'level': 4,
            'permissions': ['view_data', 'generate_reports', 'export_data'],
            'dashboard': 'analyst'
        },
        'operator': {
            'level': 3,
            'permissions': ['daily_operations', 'data_entry', 'view_tasks'],
            'dashboard': 'operator'
        },
        'user': {
            'level': 2,
            'permissions': ['basic_access', 'view_profile', 'update_profile'],
            'dashboard': 'user'
        },
        'guest': {
            'level': 1,
            'permissions': ['read_only', 'view_public_info'],
            'dashboard': 'guest'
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
    def get_dashboard(cls, role):
        return cls.ROLES.get(role, {}).get('dashboard', 'guest')
