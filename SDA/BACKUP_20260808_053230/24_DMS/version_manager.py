\"\"\"
VERSION MANAGER - Quan ly phien ban
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class VersionManager:
    \"\"\"Quản lý phiên bản\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._versions = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("VersionManager initialized")
        return True
    
    def create_version(self, document_id: str, data: Dict) -> Dict:
        \"\"\"Tạo phiên bản mới\"\"\"
        from .models.version import Version
        
        # Tính phiên bản
        existing_versions = self.get_versions(document_id)
        version_number = len(existing_versions) + 1
        version_str = f"{version_number}.0"
        
        version = Version(
            id=str(uuid.uuid4())[:8],
            document_id=document_id,
            version=version_str,
            filename=data.get('filename', ''),
            file_size=data.get('file_size', 0),
            file_type=data.get('file_type', ''),
            changes=data.get('changes', 'New version'),
            created_by=data.get('created_by', 'system'),
            is_current=data.get('is_current', True)
        )
        
        # Đánh dấu phiên bản cũ
        if version.is_current:
            for v in self._versions.values():
                if v.document_id == document_id:
                    v.is_current = False
        
        self._versions[version.id] = version
        self.logger.info(f"Version created: {document_id} -> {version_str}")
        return version.dict()
    
    def get_versions(self, document_id: str) -> List[Dict]:
        \"\"\"Lấy danh sách phiên bản\"\"\"
        versions = [v for v in self._versions.values() if v.document_id == document_id]
        return sorted([v.dict() for v in versions], key=lambda x: x['version'])
    
    def get_current_version(self, document_id: str) -> Optional[Dict]:
        \"\"\"Lấy phiên bản hiện tại\"\"\"
        for v in self._versions.values():
            if v.document_id == document_id and v.is_current:
                return v.dict()
        return None
    
    def rollback(self, document_id: str, version: str) -> Optional[Dict]:
        \"\"\"Rollback phiên bản\"\"\"
        target_version = None
        
        for v in self._versions.values():
            if v.document_id == document_id and v.version == version:
                target_version = v
                break
        
        if not target_version:
            return None
        
        # Đánh dấu tất cả là không hiện tại
        for v in self._versions.values():
            if v.document_id == document_id:
                v.is_current = False
        
        # Đánh dấu phiên bản target là hiện tại
        target_version.is_current = True
        self.logger.info(f"Rollback: {document_id} -> {version}")
        return target_version.dict()
    
    def compare_versions(self, document_id: str, version1: str, version2: str) -> Dict:
        \"\"\"So sánh phiên bản\"\"\"
        v1 = None
        v2 = None
        
        for v in self._versions.values():
            if v.document_id == document_id:
                if v.version == version1:
                    v1 = v
                elif v.version == version2:
                    v2 = v
        
        if not v1 or not v2:
            return {'error': 'Version not found'}
        
        return {
            'version1': v1.dict(),
            'version2': v2.dict(),
            'changes': 'Differences between versions'
        }
