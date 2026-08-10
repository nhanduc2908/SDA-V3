\"\"\"
DIRECTORY MANAGER - Quan ly thu muc
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
import os
from datetime import datetime


class DirectoryManager:
    \"\"\"Quản lý thư mục\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._directories = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_directories()
        self._initialized = True
        self.logger.info("DirectoryManager initialized")
        return True
    
    def _load_default_directories(self):
        \"\"\"Tạo thư mục mặc định\"\"\"
        from .models.directory import Directory
        
        default_directories = [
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
                'name': 'Images',
                'path': '/Documents/Images',
                'created_by': 'system',
                'parent_id': 'documents'
            },
            {
                'name': 'Videos',
                'path': '/Documents/Videos',
                'created_by': 'system',
                'parent_id': 'documents'
            }
        ]
        
        for dir_data in default_directories:
            dir_id = str(uuid.uuid4())[:8]
            directory = Directory(
                id=dir_id,
                name=dir_data['name'],
                path=dir_data['path'],
                created_by=dir_data['created_by'],
                parent_id=dir_data.get('parent_id')
            )
            self._directories[dir_id] = directory
    
    def create_directory(self, data: Dict) -> Dict:
        \"\"\"Tạo thư mục\"\"\"
        from .models.directory import Directory
        
        dir_id = str(uuid.uuid4())[:8]
        
        directory = Directory(
            id=dir_id,
            name=data.get('name', 'New Directory'),
            path=data.get('path', '/'),
            description=data.get('description'),
            parent_id=data.get('parent_id'),
            created_by=data.get('created_by', 'system'),
            is_public=data.get('is_public', False)
        )
        
        self._directories[dir_id] = directory
        self.logger.info(f"Directory created: {dir_id}")
        return directory.dict()
    
    def get_directory(self, dir_id: str) -> Optional[Dict]:
        \"\"\"Lấy thư mục\"\"\"
        directory = self._directories.get(dir_id)
        return directory.dict() if directory else None
    
    def get_all_directories(self) -> List[Dict]:
        \"\"\"Lấy tất cả thư mục\"\"\"
        return [d.dict() for d in self._directories.values()]
    
    def update_directory(self, dir_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật thư mục\"\"\"
        if dir_id not in self._directories:
            return None
        
        directory = self._directories[dir_id]
        for key, value in data.items():
            if hasattr(directory, key):
                setattr(directory, key, value)
        
        directory.updated_at = datetime.now()
        self.logger.info(f"Directory updated: {dir_id}")
        return directory.dict()
    
    def delete_directory(self, dir_id: str) -> bool:
        \"\"\"Xóa thư mục\"\"\"
        if dir_id in self._directories:
            # Xóa thư mục vật lý
            directory = self._directories[dir_id]
            if os.path.exists(directory.path):
                try:
                    import shutil
                    shutil.rmtree(directory.path)
                except Exception as e:
                    self.logger.error(f"Failed to delete directory: {e}")
            
            del self._directories[dir_id]
            self.logger.info(f"Directory deleted: {dir_id}")
            return True
        return False
    
    def get_directory_path(self, dir_id: str) -> List[str]:
        \"\"\"Lấy đường dẫn thư mục\"\"\"
        path = []
        current_id = dir_id
        
        while current_id:
            directory = self._directories.get(current_id)
            if not directory:
                break
            path.insert(0, directory.name)
            current_id = directory.parent_id
        
        return path
    
    def get_subdirectories(self, parent_id: str) -> List[Dict]:
        \"\"\"Lấy thư mục con\"\"\"
        return [d.dict() for d in self._directories.values() if d.parent_id == parent_id]
