\"\"\"
FILE WATCHER - Giam sat file
\"\"\"

from typing import Dict, Any, Callable, Optional
import logging
import os
import threading
import time
from datetime import datetime


class FileWatcher:
    \"\"\"Giám sát file\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._watchers = {}
        self._running = False
        self._thread = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FileWatcher initialized")
        return True
    
    def watch(self, directory: str, callback: Callable, recursive: bool = True) -> bool:
        \"\"\"Theo dõi thư mục\"\"\"
        if not os.path.exists(directory):
            self.logger.error(f"Directory not found: {directory}")
            return False
        
        self._watchers[directory] = {
            'callback': callback,
            'recursive': recursive,
            'files': self._get_files(directory, recursive),
            'last_scan': datetime.now()
        }
        
        self.logger.info(f"Watching directory: {directory}")
        return True
    
    def _get_files(self, directory: str, recursive: bool) -> Dict:
        \"\"\"Lấy danh sách file\"\"\"
        files = {}
        
        for root, dirs, filenames in os.walk(directory):
            for filename in filenames:
                file_path = os.path.join(root, filename)
                stat = os.stat(file_path)
                files[file_path] = {
                    'size': stat.st_size,
                    'mtime': stat.st_mtime
                }
            
            if not recursive:
                break
        
        return files
    
    def unwatch(self, directory: str) -> bool:
        \"\"\"Ngừng theo dõi\"\"\"
        if directory in self._watchers:
            del self._watchers[directory]
            self.logger.info(f"Unwatched directory: {directory}")
            return True
        return False
    
    def start(self):
        \"\"\"Bắt đầu giám sát\"\"\"
        if self._running:
            return
        
        self._running = True
        self._thread = threading.Thread(target=self._watch_loop)
        self._thread.daemon = True
        self._thread.start()
        self.logger.info("FileWatcher started")
    
    def stop(self):
        \"\"\"Dừng giám sát\"\"\"
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self.logger.info("FileWatcher stopped")
    
    def _watch_loop(self):
        \"\"\"Vòng lặp giám sát\"\"\"
        while self._running:
            for directory, watcher in self._watchers.items():
                try:
                    self._scan_directory(directory, watcher)
                except Exception as e:
                    self.logger.error(f"Error scanning {directory}: {e}")
            
            time.sleep(2)  # Scan every 2 seconds
    
    def _scan_directory(self, directory: str, watcher: Dict):
        \"\"\"Quét thư mục\"\"\"
        current_files = self._get_files(directory, watcher['recursive'])
        old_files = watcher['files']
        
        # Phát hiện file mới
        for file_path, info in current_files.items():
            if file_path not in old_files:
                watcher['callback']('created', file_path, info)
        
        # Phát hiện file thay đổi
        for file_path, info in current_files.items():
            if file_path in old_files:
                old_info = old_files[file_path]
                if info['mtime'] != old_info['mtime'] or info['size'] != old_info['size']:
                    watcher['callback']('modified', file_path, info)
        
        # Phát hiện file bị xóa
        for file_path in old_files:
            if file_path not in current_files:
                watcher['callback']('deleted', file_path, None)
        
        watcher['files'] = current_files
        watcher['last_scan'] = datetime.now()
