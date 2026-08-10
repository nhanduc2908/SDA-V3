\"\"\"
LOG PROCESSOR - Xu ly log
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re
import json


class LogProcessor:
    \"\"\"Xử lý log\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._processors = []
        self._filters = []
        self._enrichers = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_processors()
        self._load_filters()
        self._load_enrichers()
        self._initialized = True
        self.logger.info("LogProcessor initialized")
        return True
    
    def _load_processors(self):
        \"\"\"Tải processors\"\"\"
        self._processors = [
            self._parse_json,
            self._parse_syslog,
            self._parse_nginx,
            self._parse_apache
        ]
    
    def _load_filters(self):
        \"\"\"Tải filters\"\"\"
        self._filters = [
            self._filter_sensitive_data,
            self._filter_duplicates
        ]
    
    def _load_enrichers(self):
        \"\"\"Tải enrichers\"\"\"
        self._enrichers = [
            self._add_timestamp,
            self._add_host_info,
            self._add_environment
        ]
    
    def process(self, log_entry: Dict) -> Dict:
        \"\"\"Xử lý log entry\"\"\"
        data = log_entry.copy()
        
        # Apply processors
        for processor in self._processors:
            data = processor(data) or data
        
        # Apply filters
        for filter_func in self._filters:
            if not filter_func(data):
                return None
        
        # Apply enrichers
        for enricher in self._enrichers:
            data = enricher(data) or data
        
        return data
    
    def _parse_json(self, data: Dict) -> Dict:
        \"\"\"Parse JSON log\"\"\"
        if 'message' in data:
            try:
                parsed = json.loads(data['message'])
                if isinstance(parsed, dict):
                    data.update(parsed)
            except:
                pass
        return data
    
    def _parse_syslog(self, data: Dict) -> Dict:
        \"\"\"Parse syslog\"\"\"
        # Example: "Jan 1 00:00:00 host service[pid]: message"
        pattern = r'^(?P<timestamp>\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})\s+(?P<host>\S+)\s+(?P<service>\S+?)(?:\[(?P<pid>\d+)\])?:\s+(?P<message>.+)$'
        
        if 'message' in data:
            match = re.match(pattern, data['message'])
            if match:
                data.update(match.groupdict())
        
        return data
    
    def _parse_nginx(self, data: Dict) -> Dict:
        \"\"\"Parse nginx log\"\"\"
        # Example: "192.168.1.1 - - [01/Jan/2024:00:00:00 +0000] \"GET / HTTP/1.1\" 200 612"
        pattern = r'^(?P<ip>\S+)\s+-\s+-\s+\[(?P<timestamp>.*?)\]\s+"(?P<method>\S+)\s+(?P<url>\S+)\s+(?P<protocol>\S+)"\s+(?P<status>\d+)\s+(?P<size>\d+)$'
        
        if 'message' in data:
            match = re.match(pattern, data['message'])
            if match:
                data.update(match.groupdict())
        
        return data
    
    def _parse_apache(self, data: Dict) -> Dict:
        \"\"\"Parse apache log\"\"\"
        # Tương tự nginx
        return data
    
    def _filter_sensitive_data(self, data: Dict) -> bool:
        \"\"\"Lọc dữ liệu nhạy cảm\"\"\"
        sensitive_patterns = [
            r'password\s*=\s*\S+',
            r'token\s*=\s*\S+',
            r'secret\s*=\s*\S+',
            r'key\s*=\s*\S+'
        ]
        
        for pattern in sensitive_patterns:
            for key, value in data.items():
                if isinstance(value, str) and re.search(pattern, value, re.IGNORECASE):
                    return False
        
        return True
    
    def _filter_duplicates(self, data: Dict) -> bool:
        \"\"\"Lọc log trùng lặp\"\"\"
        # Giả lập - thực tế cần cache
        return True
    
    def _add_timestamp(self, data: Dict) -> Dict:
        \"\"\"Thêm timestamp\"\"\"
        if 'timestamp' not in data:
            from datetime import datetime
            data['timestamp'] = datetime.now().isoformat()
        return data
    
    def _add_host_info(self, data: Dict) -> Dict:
        \"\"\"Thêm host info\"\"\"
        import socket
        if 'host' not in data:
            data['host'] = socket.gethostname()
        return data
    
    def _add_environment(self, data: Dict) -> Dict:
        \"\"\"Thêm environment\"\"\"
        if 'environment' not in data:
            import os
            data['environment'] = os.getenv('ENVIRONMENT', 'production')
        return data
    
    def get_status(self) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái\"\"\"
        return {
            'initialized': self._initialized,
            'processors_count': len(self._processors),
            'filters_count': len(self._filters),
            'enrichers_count': len(self._enrichers)
        }
