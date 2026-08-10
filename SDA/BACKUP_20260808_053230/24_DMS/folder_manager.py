\"\"\"
FOLDER MANAGER - Quan ly thu muc
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class FolderManager:
    \"\"\"Quản lý thư mục\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._folders = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_folders()
        self._initialized = True
        self.logger.info("FolderManager initialized")
        return True
    
    def _load_default_folders(self):
        \"\"\"Tạo thư mục mặc định\"\"\"
        from .models.folder import Folder
        
        default_folders = [
            {
                'name': 'Root',
                'path': '/',
                'created_by': 'system'
            },
            {
                'name': 'Documents',
                'path': '/Documents',
                'created_by': 'system'
            },
            {
                'name': 'Reports',
                'path': '/Documents/Reports',
                'created_by': 'system'
            },
            {
                'name': 'Templates',
                'path': '/Documents/Templates',
                'created_by': 'system'
            }
        ]
        
        for folder_data in default_folders:
            folder_id = str(uuid.uuid4())[:8]
            folder = Folder(
                id=folder_id,
                name=folder_data['name'],
                path=folder_data['path'],
                created_by=folder_data['created_by']
            )
            self._folders[folder_id] = folder
    
    def create_folder(self, data: Dict) -> Dict:
        \"\"\"Tạo thư mục\"\"\"
        from .models.folder import Folder
        
        folder_id = str(uuid.uuid4())[:8]
        
        folder = Folder(
            id=folder_id,
            name=data.get('name', 'New Folder'),
            description=data.get('description'),
            path=data.get('path', '/'),
            parent_id=data.get('parent_id'),
            created_by=data.get('created_by', 'system')
        )
        
        self._folders[folder_id] = folder
        self.logger.info(f"Folder created: {folder_id}")
        return folder.dict()
    
    def get_folder(self, folder_id: str) -> Optional[Dict]:
        \"\"\"Lấy thư mục\"\"\"
        folder = self._folders.get(folder_id)
        return folder.dict() if folder else None
    
    def get_all_folders(self) -> List[Dict]:
        \"\"\"Lấy tất cả thư mục\"\"\"
        return [f.dict() for f in self._folders.values()]
    
    def update_folder(self, folder_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật thư mục\"\"\"
        if folder_id not in self._folders:
            return None
        
        folder = self._folders[folder_id]
        for key, value in data.items():
            if hasattr(folder, key):
                setattr(folder, key, value)
        
        folder.updated_at = datetime.now()
        self.logger.info(f"Folder updated: {folder_id}")
        return folder.dict()
    
    def delete_folder(self, folder_id: str) -> bool:
        \"\"\"Xóa thư mục\"\"\"
        if folder_id in self._folders:
            del self._folders[folder_id]
            self.logger.info(f"Folder deleted: {folder_id}")
            return True
        return False
    
    def get_folder_path(self, folder_id: str) -> List[str]:
        \"\"\"Lấy đường dẫn thư mục\"\"\"
        path = []
        current_id = folder_id
        
        while current_id:
            folder = self._folders.get(current_id)
            if not folder:
                break
            path.insert(0, folder.name)
            current_id = folder.parent_id
        
        return path
