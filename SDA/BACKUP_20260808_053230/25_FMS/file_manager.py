\"\"\"
FILE MANAGER - Quan ly file
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
import os
from datetime import datetime


class FileManager:
    \"\"\"Quản lý file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._files = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileManager initialized")
        return True
    
    def create_file(self, data: Dict) -> Dict:
        \"\"\"Tạo file mới\"\"\"
        from .models.file import File
        
        file_id = data.get('id') or str(uuid.uuid4())[:8]
        
        file = File(
            id=file_id,
            name=data.get('name', ''),
            path=data.get('path', ''),
            size=data.get('size', 0),
            extension=data.get('extension', ''),
            mime_type=data.get('mime_type', 'application/octet-stream'),
            file_type=data.get('file_type', 'unknown'),
            created_by=data.get('created_by', 'system'),
            storage_type=data.get('storage_type', 'local'),
            tags=data.get('tags', []),
            metadata=data.get('metadata', {})
        )
        
        self._files[file_id] = file
        self.logger.info(f"File created: {file_id}")
        return file.dict()
    
    def get_file(self, file_id: str) -> Optional[Dict]:
        \"\"\"Lấy file\"\"\"
        file = self._files.get(file_id)
        return file.dict() if file else None
    
    def get_all_files(self) -> List[Dict]:
        \"\"\"Lấy tất cả file\"\"\"
        return [f.dict() for f in self._files.values()]
    
    def update_file(self, file_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật file\"\"\"
        if file_id not in self._files:
            return None
        
        file = self._files[file_id]
        for key, value in data.items():
            if hasattr(file, key):
                setattr(file, key, value)
        
        file.updated_at = datetime.now()
        self.logger.info(f"File updated: {file_id}")
        return file.dict()
    
    def delete_file(self, file_id: str) -> bool:
        \"\"\"Xóa file\"\"\"
        if file_id in self._files:
            # Xóa file vật lý
            file = self._files[file_id]
            if os.path.exists(file.path):
                try:
                    os.remove(file.path)
                except Exception as e:
                    self.logger.error(f"Failed to delete file: {e}")
            
            del self._files[file_id]
            self.logger.info(f"File deleted: {file_id}")
            return True
        return False
    
    def move_file(self, file_id: str, new_path: str) -> Optional[Dict]:
        \"\"\"Di chuyển file\"\"\"
        if file_id not in self._files:
            return None
        
        file = self._files[file_id]
        old_path = file.path
        
        try:
            os.rename(old_path, new_path)
            file.path = new_path
            file.updated_at = datetime.now()
            self.logger.info(f"File moved: {file_id} -> {new_path}")
            return file.dict()
        except Exception as e:
            self.logger.error(f"Failed to move file: {e}")
            return None
    
    def get_files_by_type(self, file_type: str) -> List[Dict]:
        \"\"\"Lấy file theo loại\"\"\"
        return [f.dict() for f in self._files.values() if f.file_type == file_type]
    
    def get_files_by_extension(self, extension: str) -> List[Dict]:
        \"\"\"Lấy file theo extension\"\"\"
        return [f.dict() for f in self._files.values() if f.extension == extension]
    
    def search_files(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm file\"\"\"
        results = []
        query = query.lower()
        
        for file in self._files.values():
            if (query in file.name.lower() or 
                query in file.path.lower() or
                query in file.extension.lower()):
                results.append(file.dict())
        
        return results
