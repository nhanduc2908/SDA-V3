\"\"\"
DMS MANAGER - Quan ly DMS chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class DMSManager(metaclass=Singleton):
    \"\"\"Quản lý DMS tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._documents = {}
        self._folders = {}
        self._versions = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo DMS Manager\"\"\"
        try:
            from .document_manager import DocumentManager
            from .folder_manager import FolderManager
            from .version_manager import VersionManager
            from .metadata_manager import MetadataManager
            
            self.document_manager = DocumentManager()
            self.folder_manager = FolderManager()
            self.version_manager = VersionManager()
            self.metadata_manager = MetadataManager()
            
            self.document_manager.initialize()
            self.folder_manager.initialize()
            self.version_manager.initialize()
            self.metadata_manager.initialize()
            
            self._load_default_folders()
            self._initialized = True
            self.logger.info("DMS Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize DMS Manager: {e}")
            return False
    
    def _load_default_folders(self):
        \"\"\"Tải thư mục mặc định\"\"\"
        from .models.folder import Folder
        
        default_folders = [
            Folder(
                name="Documents",
                path="/Documents",
                created_by="system",
                is_public=True
            ),
            Folder(
                name="Reports",
                path="/Documents/Reports",
                created_by="system",
                is_public=True
            ),
            Folder(
                name="Templates",
                path="/Documents/Templates",
                created_by="system",
                is_public=False
            ),
            Folder(
                name="Archived",
                path="/Documents/Archived",
                created_by="system",
                is_public=False
            )
        ]
        
        for folder in default_folders:
            self._folders[folder.id] = folder
    
    def get_documents(self) -> List[Dict]:
        \"\"\"Lấy danh sách tài liệu\"\"\"
        return [d.dict() for d in self._documents.values()]
    
    def get_folders(self) -> List[Dict]:
        \"\"\"Lấy danh sách thư mục\"\"\"
        return [f.dict() for f in self._folders.values()]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_documents = len(self._documents)
        total_folders = len(self._folders)
        
        total_size = 0
        for doc in self._documents.values():
            total_size += doc.file_size
        
        return {
            'total_documents': total_documents,
            'total_folders': total_folders,
            'total_size': total_size,
            'active_documents': len([d for d in self._documents.values() if d.is_active])
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'dms_manager': self._initialized,
            'document_manager': hasattr(self, 'document_manager'),
            'folder_manager': hasattr(self, 'folder_manager'),
            'version_manager': hasattr(self, 'version_manager'),
            'metadata_manager': hasattr(self, 'metadata_manager')
        }
