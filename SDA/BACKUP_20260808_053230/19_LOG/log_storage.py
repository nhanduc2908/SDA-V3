\"\"\"
LOG STORAGE - Luu tru log
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json
import os
from datetime import datetime


class LogStorage:
    \"\"\"Lưu trữ log\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._storage_dir = "logs"
        self._current_file = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        if not os.path.exists(self._storage_dir):
            os.makedirs(self._storage_dir)
        
        self._current_file = self._get_log_file()
        self._initialized = True
        self.logger.info(f"LogStorage initialized: {self._storage_dir}")
        return True
    
    def _get_log_file(self) -> str:
        \"\"\"Lấy tên file log\"\"\"
        date = datetime.now().strftime("%Y-%m-%d")
        return f"{self._storage_dir}/log_{date}.json"
    
    def save(self, log_entry) -> bool:
        \"\"\"Lưu log entry\"\"\"
        try:
            # Kiểm tra file mới
            new_file = self._get_log_file()
            if new_file != self._current_file:
                self._current_file = new_file
            
            # Ghi log
            with open(self._current_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry.dict(), ensure_ascii=False) + '\n')
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save log: {e}")
            return False
    
    def read(self, date: str = None, limit: int = None) -> List[Dict]:
        \"\"\"Đọc log\"\"\"
        try:
            if not date:
                date = datetime.now().strftime("%Y-%m-%d")
            
            file_path = f"{self._storage_dir}/log_{date}.json"
            if not os.path.exists(file_path):
                return []
            
            logs = []
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        logs.append(json.loads(line))
            
            if limit:
                logs = logs[-limit:]
            
            return logs
            
        except Exception as e:
            self.logger.error(f"Failed to read logs: {e}")
            return []
    
    def search(self, keyword: str, date: str = None) -> List[Dict]:
        \"\"\"Tìm kiếm log\"\"\"
        logs = self.read(date)
        return [l for l in logs if keyword.lower() in str(l).lower()]
    
    def get_size(self, date: str = None) -> int:
        \"\"\"Lấy kích thước\"\"\"
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        file_path = f"{self._storage_dir}/log_{date}.json"
        if os.path.exists(file_path):
            return os.path.getsize(file_path)
        return 0
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        files = os.listdir(self._storage_dir)
        total_size = 0
        total_logs = 0
        
        for file in files:
            if file.startswith('log_') and file.endswith('.json'):
                file_path = os.path.join(self._storage_dir, file)
                total_size += os.path.getsize(file_path)
                # Đếm số dòng (ước lượng)
                with open(file_path, 'r') as f:
                    total_logs += sum(1 for _ in f)
        
        return {
            'storage_dir': self._storage_dir,
            'total_files': len(files),
            'total_size': total_size,
            'total_logs': total_logs,
            'current_file': self._current_file
        }
