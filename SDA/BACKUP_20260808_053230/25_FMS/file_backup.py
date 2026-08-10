\"\"\"
FILE BACKUP - Sao luu file
\"\"\"

from typing import Dict, Any, Optional, List
import logging
import os
import shutil
import uuid
from datetime import datetime


class FileBackup:
    \"\"\"Sao lưu file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._backup_root = "backups"
        self._backups = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        os.makedirs(self._backup_root, exist_ok=True)
        self._initialized = True
        self.logger.info("FileBackup initialized")
        return True
    
    def create_backup(self, file_path: str, description: str = None) -> Optional[Dict]:
        \"\"\"Tạo bản sao lưu\"\"\"
        if not os.path.exists(file_path):
            return None
        
        backup_id = str(uuid.uuid4())[:8]
        filename = os.path.basename(file_path)
        backup_path = f"{self._backup_root}/{backup_id}_{filename}"
        
        try:
            shutil.copy2(file_path, backup_path)
            
            backup = {
                'id': backup_id,
                'file_path': file_path,
                'backup_path': backup_path,
                'filename': filename,
                'description': description,
                'created_at': datetime.now().isoformat(),
                'size': os.path.getsize(file_path)
            }
            
            self._backups[backup_id] = backup
            self.logger.info(f"Backup created: {backup_id}")
            return backup
            
        except Exception as e:
            self.logger.error(f"Failed to create backup: {e}")
            return None
    
    def restore_backup(self, backup_id: str, destination: str = None) -> bool:
        \"\"\"Phục hồi từ bản sao lưu\"\"\"
        if backup_id not in self._backups:
            return False
        
        backup = self._backups[backup_id]
        backup_path = backup['backup_path']
        
        if not os.path.exists(backup_path):
            self.logger.error(f"Backup file not found: {backup_path}")
            return False
        
        if not destination:
            destination = backup['file_path']
        
        try:
            shutil.copy2(backup_path, destination)
            self.logger.info(f"Backup restored: {backup_id} -> {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to restore backup: {e}")
            return False
    
    def get_backups(self, file_path: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách backup\"\"\"
        if file_path:
            return [b for b in self._backups.values() if b['file_path'] == file_path]
        return list(self._backups.values())
    
    def delete_backup(self, backup_id: str) -> bool:
        \"\"\"Xóa bản sao lưu\"\"\"
        if backup_id not in self._backups:
            return False
        
        backup = self._backups[backup_id]
        if os.path.exists(backup['backup_path']):
            try:
                os.remove(backup['backup_path'])
            except Exception as e:
                self.logger.error(f"Failed to delete backup file: {e}")
        
        del self._backups[backup_id]
        self.logger.info(f"Backup deleted: {backup_id}")
        return True
