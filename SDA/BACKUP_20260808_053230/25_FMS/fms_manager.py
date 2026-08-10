\"\"\"
FMS MANAGER - Quan ly FMS chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class FMSManager(metaclass=Singleton):
    \"\"\"Quản lý FMS tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._files = {}
        self._directories = {}
        self._storage_usage = 0
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo FMS Manager\"\"\"
        try:
            from .file_manager import FileManager
            from .directory_manager import DirectoryManager
            from .file_storage import FileStorage
            from .file_metadata import FileMetadata
            
            self.file_manager = FileManager()
            self.directory_manager = DirectoryManager()
            self.file_storage = FileStorage()
            self.file_metadata = FileMetadata()
            
            self.file_manager.initialize()
            self.directory_manager.initialize()
            self.file_storage.initialize()
            self.file_metadata.initialize()
            
            self._load_default_directories()
            self._initialized = True
            self.logger.info("FMS Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize FMS Manager: {e}")
            return False
    
    def _load_default_directories(self):
        \"\"\"Tải thư mục mặc định\"\"\"
        from .models.directory import Directory
        
        default_directories = [
            Directory(
                name="Root",
                path="/",
                created_by="system"
            ),
            Directory(
                name="Documents",
                path="/Documents",
                created_by="system",
                is_public=True
            ),
            Directory(
                name="Images",
                path="/Images",
                created_by="system",
                is_public=True
            ),
            Directory(
                name="Videos",
                path="/Videos",
                created_by="system",
                is_public=False
            ),
            Directory(
                name="Archives",
                path="/Archives",
                created_by="system",
                is_public=False
            )
        ]
        
        for directory in default_directories:
            self._directories[directory.id] = directory
    
    def get_files(self) -> List[Dict]:
        \"\"\"Lấy danh sách file\"\"\"
        return [f.dict() for f in self._files.values()]
    
    def get_directories(self) -> List[Dict]:
        \"\"\"Lấy danh sách thư mục\"\"\"
        return [d.dict() for d in self._directories.values()]
    
    def get_storage_usage(self) -> Dict[str, Any]:
        \"\"\"Lấy thông tin sử dụng lưu trữ\"\"\"
        total_files = len(self._files)
        total_size = sum(f.size for f in self._files.values())
        
        # Thống kê theo loại
        type_stats = {}
        for f in self._files.values():
            file_type = f.file_type
            type_stats[file_type] = type_stats.get(file_type, 0) + f.size
        
        return {
            'total_files': total_files,
            'total_size': total_size,
            'by_type': type_stats,
            'storage_limit': 10 * 1024 * 1024 * 1024,  # 10GB
            'usage_percent': (total_size / (10 * 1024 * 1024 * 1024)) * 100
        }
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_files': len(self._files),
            'total_directories': len(self._directories),
            'storage_usage': self.get_storage_usage(),
            'active_files': len([f for f in self._files.values() if f.status == 'active'])
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'fms_manager': self._initialized,
            'file_manager': hasattr(self, 'file_manager'),
            'directory_manager': hasattr(self, 'directory_manager'),
            'file_storage': hasattr(self, 'file_storage'),
            'file_metadata': hasattr(self, 'file_metadata')
        }
