\"\"\"
FILE CLEANER - Don dep file
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import os
import shutil
from datetime import datetime, timedelta


class FileCleaner:
    \"\"\"Dọn dẹp file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileCleaner initialized")
        return True
    
    def clean_old_files(self, directory: str, days: int = 30) -> Dict:
        \"\"\"Dọn dẹp file cũ\"\"\"
        if not os.path.exists(directory):
            return {'error': 'Directory not found'}
        
        cutoff = datetime.now() - timedelta(days=days)
        cleaned = 0
        size_freed = 0
        errors = 0
        
        for root, dirs, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
                    if mtime < cutoff:
                        size_freed += os.path.getsize(file_path)
                        os.remove(file_path)
                        cleaned += 1
                except Exception as e:
                    self.logger.error(f"Failed to clean {file_path}: {e}")
                    errors += 1
        
        self.logger.info(f"Cleaned {cleaned} files, freed {size_freed} bytes")
        
        return {
            'cleaned_files': cleaned,
            'size_freed': size_freed,
            'errors': errors
        }
    
    def clean_empty_directories(self, directory: str) -> Dict:
        \"\"\"Dọn dẹp thư mục rỗng\"\"\"
        if not os.path.exists(directory):
            return {'error': 'Directory not found'}
        
        removed = 0
        errors = 0
        
        for root, dirs, files in os.walk(directory, topdown=False):
            for dir_name in dirs:
                dir_path = os.path.join(root, dir_name)
                try:
                    if not os.listdir(dir_path):
                        os.rmdir(dir_path)
                        removed += 1
                except Exception as e:
                    self.logger.error(f"Failed to remove {dir_path}: {e}")
                    errors += 1
        
        return {
            'removed_directories': removed,
            'errors': errors
        }
    
    def get_usage_stats(self, directory: str) -> Dict:
        \"\"\"Lấy thống kê sử dụng\"\"\"
        if not os.path.exists(directory):
            return {'error': 'Directory not found'}
        
        total_size = 0
        file_count = 0
        directory_count = 0
        
        for root, dirs, files in os.walk(directory):
            directory_count += 1
            for file in files:
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)
                file_count += 1
        
        return {
            'total_files': file_count,
            'total_size': total_size,
            'total_directories': directory_count
        }
