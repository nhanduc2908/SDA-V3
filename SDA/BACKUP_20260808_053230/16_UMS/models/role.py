\"\"\"
ROLE MODEL - Model vai tro (10 roles)
\"\"\"

from typing import List, Optional
from enum import Enum
from pydantic import BaseModel, Field


class RoleType(str, Enum):
    \"\"\"10 loại vai trò\"\"\"
    ADMIN = "admin"
    SUPER_USER = "super_user"
    MANAGER = "manager"
    EDITOR = "editor"
    AUTHOR = "author"
    REVIEWER = "reviewer"
    CONTRIBUTOR = "contributor"
    VIEWER = "viewer"
    GUEST = "guest"
    API = "api"


class Role(BaseModel):
    \"\"\"Model vai trò\"\"\"
    
    id: Optional[int] = None
    name: RoleType
    display_name: str
    description: Optional[str] = None
    permissions: List[str] = Field(default_factory=list)
    priority: int = 0  # 0 cao nhất
    is_system_role: bool = False
    
    class Config:
        use_enum_values = True


# ============================================================
# 10 ROLES DEFINITION
# ============================================================

ROLE_DEFINITIONS = {
    RoleType.ADMIN: {
        'display_name': 'Quản trị viên',
        'description': 'Toàn quyền quản trị hệ thống',
        'permissions': ['*'],
        'priority': 0,
        'is_system_role': True
    },
    RoleType.SUPER_USER: {
        'display_name': 'Siêu người dùng',
        'description': 'Quyền cao cấp, gần như admin',
        'permissions': ['user:*', 'group:*', 'role:*', 'system:read', 'system:write'],
        'priority': 1,
        'is_system_role': True
    },
    RoleType.MANAGER: {
        'display_name': 'Quản lý',
        'description': 'Quản lý người dùng và nhóm',
        'permissions': ['user:read', 'user:write', 'group:read', 'group:write', 'report:read'],
        'priority': 2,
        'is_system_role': True
    },
    RoleType.EDITOR: {
        'display_name': 'Biên tập viên',
        'description': 'Chỉnh sửa và xuất bản nội dung',
        'permissions': ['content:read', 'content:write', 'content:publish', 'document:read', 'document:write'],
        'priority': 3,
        'is_system_role': False
    },
    RoleType.AUTHOR: {
        'display_name': 'Tác giả',
        'description': 'Tạo và quản lý nội dung của mình',
        'permissions': ['content:read', 'content:write', 'document:read', 'document:write'],
        'priority': 4,
        'is_system_role': False
    },
    RoleType.REVIEWER: {
        'display_name': 'Người duyệt',
        'description': 'Duyệt và đánh giá nội dung',
        'permissions': ['content:read', 'content:review', 'document:read'],
        'priority': 5,
        'is_system_role': False
    },
    RoleType.CONTRIBUTOR: {
        'display_name': 'Người đóng góp',
        'description': 'Đóng góp nội dung',
        'permissions': ['content:read', 'content:write', 'document:read'],
        'priority': 6,
        'is_system_role': False
    },
    RoleType.VIEWER: {
        'display_name': 'Người xem',
        'description': 'Chỉ xem nội dung',
        'permissions': ['content:read', 'document:read', 'dashboard:read'],
        'priority': 7,
        'is_system_role': False
    },
    RoleType.GUEST: {
        'display_name': 'Khách',
        'description': 'Truy cập hạn chế',
        'permissions': ['content:read', 'public:read'],
        'priority': 8,
        'is_system_role': False
    },
    RoleType.API: {
        'display_name': 'API Access',
        'description': 'Truy cập API',
        'permissions': ['api:read', 'api:write'],
        'priority': 9,
        'is_system_role': True
    }
}

def get_role(name: str) -> Optional[Role]:
    \"\"\"Lấy vai trò theo tên\"\"\"
    if name not in ROLE_DEFINITIONS:
        return None
    
    data = ROLE_DEFINITIONS[name]
    return Role(
        name=name,
        display_name=data['display_name'],
        description=data['description'],
        permissions=data['permissions'],
        priority=data['priority'],
        is_system_role=data['is_system_role']
    )

def get_all_roles() -> List[Role]:
    \"\"\"Lấy tất cả vai trò\"\"\"
    return [get_role(name) for name in RoleType.__members__.keys()]

def get_roles_by_priority() -> List[Role]:
    \"\"\"Lấy vai trò theo thứ tự ưu tiên\"\"\"
    roles = get_all_roles()
    return sorted(roles, key=lambda r: r.priority)
