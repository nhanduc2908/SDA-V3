\"\"\"
FILE METADATA - Quan ly metadata file
\"\"\"

from typing import Dict, Any, Optional
import logging
import os
import json
from datetime import datetime


class FileMetadata:
    \"\"\"Quản lý metadata file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._metadata_store = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileMetadata initialized")
        return True
    
    def extract_metadata(self, file_path: str) -> Dict:
        \"\"\"Trích xuất metadata từ file\"\"\"
        if not os.path.exists(file_path):
            return {'error': 'File not found'}
        
        stat = os.stat(file_path)
        filename = os.path.basename(file_path)
        name, ext = os.path.splitext(filename)
        
        metadata = {
            'filename': filename,
            'name': name,
            'extension': ext[1:].lower() if ext else '',
            'size': stat.st_size,
            'created_at': datetime.fromtimestamp(stat.st_ctime).isoformat(),
            'modified_at': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'accessed_at': datetime.fromtimestamp(stat.st_atime).isoformat(),
            'permissions': oct(stat.st_mode)[-3:],
            'owner': stat.st_uid,
            'group': stat.st_gid
        }
        
        return metadata
    
    def get_metadata(self, file_id: str) -> Optional[Dict]:
        \"\"\"Lấy metadata\"\"\"
        return self._metadata_store.get(file_id)
    
    def set_metadata(self, file_id: str, metadata: Dict) -> bool:
        \"\"\"Lưu metadata\"\"\"
        self._metadata_store[file_id] = metadata
        self.logger.info(f"Metadata saved for: {file_id}")
        return True
    
    def update_metadata(self, file_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật metadata\"\"\"
        if file_id not in self._metadata_store:
            return None
        
        metadata = self._metadata_store[file_id]
        metadata.update(data)
        metadata['updated_at'] = datetime.now().isoformat()
        
        self.logger.info(f"Metadata updated for: {file_id}")
        return metadata
    
    def delete_metadata(self, file_id: str) -> bool:
        \"\"\"Xóa metadata\"\"\"
        if file_id in self._metadata_store:
            del self._metadata_store[file_id]
            self.logger.info(f"Metadata deleted for: {file_id}")
            return True
        return False
    
    def search_metadata(self, query: Dict) -> List[Dict]:
        \"\"\"Tìm kiếm metadata\"\"\"
        results = []
        
        for file_id, metadata in self._metadata_store.items():
            matched = True
            for key, value in query.items():
                if key not in metadata or metadata[key] != value:
                    matched = False
                    break
            
            if matched:
                results.append({
                    'file_id': file_id,
                    'metadata': metadata
                })
        
        return results
