"""
SDA System v3.0 - Account / Role configuration
"""

import hashlib

def sha256_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

ROLE_DEFINITIONS = [
    {"username": "demo_superadmin", "official_username": "superadmin", "display_role": "Super Admin", "level": 10, "icon": "👑", "color": "#F7C948", "permissions": {"dashboard", "system", "security", "users", "roles", "audit", "data_import", "data_analysis", "reports", "settings", "backup", "ai"}},
    {"username": "demo_sysadmin", "official_username": "sysadmin", "display_role": "System Admin", "level": 9, "icon": "⚙️", "color": "#AAB4C3", "permissions": {"dashboard", "system", "users", "roles", "audit", "data_import", "data_analysis", "reports", "settings", "backup"}},
    {"username": "demo_secadmin", "official_username": "secadmin", "display_role": "Security Admin", "level": 8, "icon": "🔐", "color": "#FFD166", "permissions": {"dashboard", "security", "users", "audit", "data_import", "data_analysis", "reports", "settings"}},
    {"username": "demo_dba", "official_username": "dba", "display_role": "DBA", "level": 7, "icon": "🗄️", "color": "#8BD3DD", "permissions": {"dashboard", "data_import", "data_analysis", "reports", "backup", "audit"}},
    {"username": "demo_opsmanager", "official_username": "opsmanager", "display_role": "Ops Manager", "level": 6, "icon": "📊", "color": "#64E6D0", "permissions": {"dashboard", "data_import", "data_analysis", "reports", "audit"}},
    {"username": "demo_teamleader", "official_username": "teamleader", "display_role": "Team Leader", "level": 5, "icon": "👥", "color": "#C8A7FF", "permissions": {"dashboard", "data_import", "data_analysis", "reports"}},
    {"username": "demo_analyst", "official_username": "analyst", "display_role": "Analyst", "level": 4, "icon": "📈", "color": "#74C0FC", "permissions": {"dashboard", "data_import", "data_analysis", "reports"}},
    {"username": "demo_auditor", "official_username": "auditor", "display_role": "Auditor", "level": 3, "icon": "📝", "color": "#B8C0FF", "permissions": {"dashboard", "audit", "reports"}},
    {"username": "demo_user", "official_username": "user", "display_role": "User", "level": 2, "icon": "👤", "color": "#7BDFF2", "permissions": {"dashboard", "data_analysis"}},
    {"username": "demo_guest", "official_username": "guest", "display_role": "Guest", "level": 1, "icon": "👋", "color": "#A0AEC0", "permissions": {"dashboard"}},
]

ACCOUNTS = {}

for role in ROLE_DEFINITIONS:
    demo_user = role["username"]
    official_user = role["official_username"]
    demo_password = f'{demo_user.removeprefix("demo_")}@Demo123'
    official_password = f'{official_user}@Official123'
    common = {"display_role": role["display_role"], "level": role["level"], "icon": role["icon"], "color": role["color"], "permissions": set(role["permissions"])}
    ACCOUNTS[demo_user] = {**common, "username": demo_user, "mode": "DEMO", "password_hash": sha256_password(demo_password)}
    ACCOUNTS[official_user] = {**common, "username": official_user, "mode": "OFFICIAL", "password_hash": sha256_password(official_password)}