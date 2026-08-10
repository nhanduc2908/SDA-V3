\"\"\"
GROUP MANAGER - Quan ly nhom nguoi dung
\"\"\"

from typing import List, Dict, Optional
from datetime import datetime
import logging
from ..models.group import Group


class GroupManager:
    \"\"\"Quản lý nhóm\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._groups = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_groups()
        self._initialized = True
        self.logger.info(f"GroupManager initialized with {len(self._groups)} groups")
        return True
    
    def _load_default_groups(self):
        \"\"\"Tạo groups mặc định\"\"\"
        default_groups = [
            {'name': 'administrators', 'display_name': 'Quản trị viên', 'description': 'Nhóm quản trị'},
            {'name': 'managers', 'display_name': 'Quản lý', 'description': 'Nhóm quản lý'},
            {'name': 'editors', 'display_name': 'Biên tập', 'description': 'Nhóm biên tập'},
            {'name': 'authors', 'display_name': 'Tác giả', 'description': 'Nhóm tác giả'},
            {'name': 'viewers', 'display_name': 'Người xem', 'description': 'Nhóm người xem'},
            {'name': 'guests', 'display_name': 'Khách', 'description': 'Nhóm khách'},
            {'name': 'api_users', 'display_name': 'API Users', 'description': 'Nhóm API'},
        ]
        
        for group_data in default_groups:
            group = Group(
                name=group_data['name'],
                display_name=group_data['display_name'],
                description=group_data['description'],
                roles=[]
            )
            self._groups[group.name] = group
    
    def create_group(self, group_data: Dict) -> Optional[Group]:
        \"\"\"Tạo nhóm mới\"\"\"
        name = group_data.get('name')
        if name in self._groups:
            return None
        
        group = Group(
            name=name,
            display_name=group_data.get('display_name', name),
            description=group_data.get('description', ''),
            members=group_data.get('members', []),
            roles=group_data.get('roles', []),
            created_by=group_data.get('created_by')
        )
        
        self._groups[name] = group
        self.logger.info(f"Group created: {name}")
        return group
    
    def get_group(self, name: str) -> Optional[Group]:
        \"\"\"Lấy nhóm\"\"\"
        return self._groups.get(name)
    
    def get_all_groups(self) -> List[Group]:
        \"\"\"Lấy tất cả nhóm\"\"\"
        return list(self._groups.values())
    
    def update_group(self, name: str, data: Dict) -> bool:
        \"\"\"Cập nhật nhóm\"\"\"
        if name not in self._groups:
            return False
        
        group = self._groups[name]
        for key, value in data.items():
            if hasattr(group, key):
                setattr(group, key, value)
        
        group.updated_at = datetime.now()
        self.logger.info(f"Group updated: {name}")
        return True
    
    def delete_group(self, name: str) -> bool:
        \"\"\"Xóa nhóm\"\"\"
        if name in self._groups:
            del self._groups[name]
            self.logger.info(f"Group deleted: {name}")
            return True
        return False
    
    def add_member(self, group_name: str, username: str) -> bool:
        \"\"\"Thêm thành viên\"\"\"
        if group_name not in self._groups:
            return False
        
        group = self._groups[group_name]
        if username not in group.members:
            group.members.append(username)
            self.logger.info(f"User {username} added to group {group_name}")
            return True
        return False
    
    def remove_member(self, group_name: str, username: str) -> bool:
        \"\"\"Xóa thành viên\"\"\"
        if group_name not in self._groups:
            return False
        
        group = self._groups[group_name]
        if username in group.members:
            group.members.remove(username)
            self.logger.info(f"User {username} removed from group {group_name}")
            return True
        return False
    
    def get_groups_by_user(self, username: str) -> List[Group]:
        \"\"\"Lấy nhóm của user\"\"\"
        return [g for g in self._groups.values() if username in g.members]
    
    def get_users_by_group(self, group_name: str) -> List[str]:
        \"\"\"Lấy thành viên của nhóm\"\"\"
        group = self.get_group(group_name)
        return group.members if group else []
