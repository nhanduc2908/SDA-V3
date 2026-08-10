\"\"\"
LOG COLLECTOR - Thu thap log tu cac nguon
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import threading
import time
import os
import glob


class LogCollector:
    \"\"\"Thu thập log từ các nguồn\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._collectors = {}
        self._running = False
        self._thread = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_collectors()
        self._initialized = True
        self.logger.info("LogCollector initialized")
        return True
    
    def _load_collectors(self):
        \"\"\"Tải các collector\"\"\"
        self._collectors = {
            'file': {
                'enabled': True,
                'paths': ['/var/log/*.log', 'logs/*.log'],
                'interval': 10
            },
            'syslog': {
                'enabled': False,
                'host': 'localhost',
                'port': 514
            },
            'journal': {
                'enabled': False,
                'units': ['systemd', 'nginx', 'mysql']
            }
        }
    
    def start(self):
        \"\"\"Bắt đầu thu thập\"\"\"
        if self._running:
            return
        
        self._running = True
        self._thread = threading.Thread(target=self._collect_loop)
        self._thread.daemon = True
        self._thread.start()
        self.logger.info("Log collection started")
    
    def stop(self):
        \"\"\"Dừng thu thập\"\"\"
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self.logger.info("Log collection stopped")
    
    def _collect_loop(self):
        \"\"\"Vòng lặp thu thập\"\"\"
        while self._running:
            try:
                if self._collectors.get('file', {}).get('enabled'):
                    self._collect_from_files()
                
                time.sleep(10)
                
            except Exception as e:
                self.logger.error(f"Collection error: {e}")
    
    def _collect_from_files(self):
        \"\"\"Thu thập từ file\"\"\"
        collector = self._collectors.get('file', {})
        paths = collector.get('paths', [])
        
        for pattern in paths:
            for file_path in glob.glob(pattern):
                self._process_file(file_path)
    
    def _process_file(self, file_path: str):
        \"\"\"Xử lý file log\"\"\"
        try:
            # Đọc file và xử lý
            with open(file_path, 'r') as f:
                lines = f.readlines()
                for line in lines:
                    self._process_line(line, file_path)
        except Exception as e:
            self.logger.error(f"Error processing file {file_path}: {e}")
    
    def _process_line(self, line: str, source: str):
        \"\"\"Xử lý dòng log\"\"\"
        # Parse log line và gửi đến processor
        from ..log_manager import LogManager
        log_manager = LogManager()
        
        # Parse log line thành các field
        # Giả lập parse
        log_manager.log(
            level='INFO',
            message=line.strip(),
            source=source,
            data={'line': line}
        )
    
    def get_status(self) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái\"\"\"
        return {
            'running': self._running,
            'collectors': self._collectors,
            'initialized': self._initialized
        }
