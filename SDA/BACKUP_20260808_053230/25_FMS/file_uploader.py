\"\"\"
FILE UPLOADER - Upload file
\"\"\"

from typing import Dict, Any, Optional
import logging
import os
import uuid
import shutil
from datetime import datetime


class FileUploader:
    \"\"\"Upload file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._upload_dir = "uploads"
        self._max_file_size = 100 * 1024 * 1024  # 100MB
        self._allowed_extensions = [
            'pdf', 'doc', 'docx', 'xls', 'xlsx', 'ppt', 'pptx',
            'txt', 'csv', 'json', 'xml',
            'jpg', 'jpeg', 'png', 'gif', 'svg',
            'mp4', 'avi', 'mkv', 'mov',
            'mp3', 'wav', 'flac',
            'zip', 'rar', '7z', 'tar', 'gz'
        ]
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        os.makedirs(self._upload_dir, exist_ok=True)
        self._initialized = True
        self.logger.info("FileUploader initialized")
        return True
    
    def upload(self, file_data: bytes, filename: str, metadata: Dict = None) -> Dict:
        \"\"\"Upload file\"\"\"
        # Kiểm tra kích thước
        if len(file_data) > self._max_file_size:
            return {'error': f'File size exceeds limit ({self._max_file_size} bytes)'}
        
        # Kiểm tra extension
        ext = filename.split('.')[-1].lower()
        if ext not in self._allowed_extensions:
            return {'error': f'File type {ext} not allowed'}
        
        # Tạo ID
        file_id = str(uuid.uuid4())[:8]
        save_path = f"{self._upload_dir}/{file_id}_{filename}"
        
        # Lưu file
        try:
            with open(save_path, 'wb') as f:
                f.write(file_data)
        except Exception as e:
            self.logger.error(f"Failed to save file: {e}")
            return {'error': str(e)}
        
        self.logger.info(f"File uploaded: {filename} -> {file_id}")
        
        return {
            'id': file_id,
            'filename': filename,
            'path': save_path,
            'size': len(file_data),
            'extension': ext,
            'uploaded_at': datetime.now().isoformat()
        }
    
    def upload_chunk(self, chunk_data: bytes, upload_id: str, chunk_index: int) -> Dict:
        \"\"\"Upload chunk (phân đoạn)\"\"\"
        chunk_dir = f"{self._upload_dir}/chunks/{upload_id}"
        os.makedirs(chunk_dir, exist_ok=True)
        
        chunk_path = f"{chunk_dir}/chunk_{chunk_index}"
        
        try:
            with open(chunk_path, 'wb') as f:
                f.write(chunk_data)
        except Exception as e:
            self.logger.error(f"Failed to upload chunk: {e}")
            return {'error': str(e)}
        
        return {
            'upload_id': upload_id,
            'chunk_index': chunk_index,
            'size': len(chunk_data)
        }
    
    def complete_upload(self, upload_id: str, filename: str) -> Dict:
        \"\"\"Hoàn tất upload nhiều chunk\"\"\"
        chunk_dir = f"{self._upload_dir}/chunks/{upload_id}"
        
        if not os.path.exists(chunk_dir):
            return {'error': 'Upload not found'}
        
        # Ghép các chunk
        chunks = sorted(os.listdir(chunk_dir))
        file_path = f"{self._upload_dir}/{upload_id}_{filename}"
        
        try:
            with open(file_path, 'wb') as output_file:
                for chunk in chunks:
                    chunk_path = f"{chunk_dir}/{chunk}"
                    with open(chunk_path, 'rb') as chunk_file:
                        output_file.write(chunk_file.read())
                    os.remove(chunk_path)
            
            os.rmdir(chunk_dir)
        except Exception as e:
            self.logger.error(f"Failed to complete upload: {e}")
            return {'error': str(e)}
        
        return {
            'id': upload_id,
            'filename': filename,
            'path': file_path,
            'size': os.path.getsize(file_path)
        }
    
    def get_allowed_extensions(self) -> List[str]:
        \"\"\"Lấy danh sách extension cho phép\"\"\"
        return self._allowed_extensions
    
    def add_allowed_extension(self, ext: str) -> bool:
        \"\"\"Thêm extension cho phép\"\"\"
        if ext in self._allowed_extensions:
            return False
        
        self._allowed_extensions.append(ext)
        self.logger.info(f"Allowed extension added: {ext}")
        return True
