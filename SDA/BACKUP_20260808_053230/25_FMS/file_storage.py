\"\"\"
FILE STORAGE - Luu tru file
\"\"\"

from typing import Dict, Any, Optional
import logging
import os
import shutil


class FileStorage:
    \"\"\"Lưu trữ file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._storage_root = "storage"
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        os.makedirs(self._storage_root, exist_ok=True)
        self._initialized = True
        self.logger.info("FileStorage initialized")
        return True
    
    def save(self, file_path: str, destination: str = None) -> Optional[str]:
        \"\"\"Lưu file vào storage\"\"\"
        if not os.path.exists(file_path):
            return None
        
        if not destination:
            import uuid
            destination = f"{self._storage_root}/{uuid.uuid4()}_{os.path.basename(file_path)}"
        
        try:
            shutil.copy2(file_path, destination)
            self.logger.info(f"File saved: {destination}")
            return destination
            
        except Exception as e:
            self.logger.error(f"Failed to save file: {e}")
            return None
    
    def load(self, file_path: str) -> Optional[bytes]:
        \"\"\"Đọc file từ storage\"\"\"
        if not os.path.exists(file_path):
            return None
        
        try:
            with open(file_path, 'rb') as f:
                return f.read()
                
        except Exception as e:
            self.logger.error(f"Failed to load file: {e}")
            return None
    
    def delete(self, file_path: str) -> bool:
        \"\"\"Xóa file khỏi storage\"\"\"
        if not os.path.exists(file_path):
            return True
        
        try:
            os.remove(file_path)
            self.logger.info(f"File deleted: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to delete file: {e}")
            return False
    
    def move(self, source: str, destination: str) -> bool:
        \"\"\"Di chuyển file\"\"\"
        try:
            shutil.move(source, destination)
            self.logger.info(f"File moved: {source} -> {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to move file: {e}")
            return False
    
    def exists(self, file_path: str) -> bool:
        \"\"\"Kiểm tra file tồn tại\"\"\"
        return os.path.exists(file_path)
    
    def get_size(self, file_path: str) -> int:
        \"\"\"Lấy kích thước file\"\"\"
        if os.path.exists(file_path):
            return os.path.getsize(file_path)
        return 0
    
    def get_storage_info(self) -> Dict:
        \"\"\"Lấy thông tin storage\"\"\"
        total_size = 0
        file_count = 0
        
        for root, dirs, files in os.walk(self._storage_root):
            for file in files:
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)
                file_count += 1
        
        return {
            'storage_root': self._storage_root,
            'total_files': file_count,
            'total_size': total_size
        }
