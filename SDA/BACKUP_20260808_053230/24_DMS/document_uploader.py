\"\"\"
DOCUMENT UPLOADER - Upload tai lieu
\"\"\"

from typing import Dict, Any, Optional
import logging
import os
import uuid


class DocumentUploader:
    \"\"\"Upload tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._upload_dir = "uploads"
        self._allowed_types = {
            'pdf': 'application/pdf',
            'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'txt': 'text/plain',
            'jpg': 'image/jpeg',
            'png': 'image/png'
        }
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        os.makedirs(self._upload_dir, exist_ok=True)
        self._initialized = True
        self.logger.info("DocumentUploader initialized")
        return True
    
    def upload(self, file_data: bytes, filename: str, metadata: Dict = None) -> Dict:
        \"\"\"Upload tài liệu\"\"\"
        # Kiểm tra file type
        ext = filename.split('.')[-1].lower()
        if ext not in self._allowed_types:
            return {'error': f'File type {ext} not allowed'}
        
        # Tạo ID
        doc_id = str(uuid.uuid4())[:8]
        save_path = f"{self._upload_dir}/{doc_id}_{filename}"
        
        # Lưu file
        try:
            with open(save_path, 'wb') as f:
                f.write(file_data)
        except Exception as e:
            self.logger.error(f"Failed to save file: {e}")
            return {'error': str(e)}
        
        self.logger.info(f"File uploaded: {filename} -> {doc_id}")
        
        return {
            'id': doc_id,
            'filename': filename,
            'path': save_path,
            'size': len(file_data),
            'type': ext,
            'mime_type': self._allowed_types.get(ext, 'application/octet-stream')
        }
    
    def get_allowed_types(self) -> Dict:
        \"\"\"Lấy danh sách loại file cho phép\"\"\"
        return self._allowed_types
    
    def add_allowed_type(self, ext: str, mime_type: str) -> bool:
        \"\"\"Thêm loại file cho phép\"\"\"
        if ext in self._allowed_types:
            return False
        
        self._allowed_types[ext] = mime_type
        self.logger.info(f"Allowed type added: {ext}")
        return True
