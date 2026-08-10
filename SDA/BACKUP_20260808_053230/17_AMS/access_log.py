\"\"\"
ACCESS LOG - Log truy cap
\"\"\"

from typing import Dict, Any, List
from datetime import datetime
import logging


class AccessLog:
    \"\"\"Ghi log truy cập\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._logs = []
        self._max_logs = 10000
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("AccessLog initialized")
        return True
    
    def log(self, username: str, resource: str, action: str, allowed: bool, reason: str = None):
        \"\"\"Ghi log truy cập\"\"\"
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'username': username,
            'resource': resource,
            'action': action,
            'allowed': allowed,
            'reason': reason,
            'ip': None,
            'user_agent': None
        }
        
        self._logs.append(log_entry)
        
        # Giới hạn số log
        if len(self._logs) > self._max_logs:
            self._logs = self._logs[-self._max_logs:]
        
        # Ghi vào log file
        status = "ALLOWED" if allowed else "DENIED"
        self.logger.info(f"ACCESS {status}: {username} -> {action}:{resource} ({reason})")
    
    def get_logs(self, username: str = None, resource: str = None, limit: int = 100) -> List[Dict]:
        \"\"\"Lấy log\"\"\"
        logs = self._logs
        
        if username:
            logs = [l for l in logs if l['username'] == username]
        
        if resource:
            logs = [l for l in logs if l['resource'] == resource]
        
        return logs[-limit:]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._logs)
        allowed = sum(1 for l in self._logs if l['allowed'])
        denied = total - allowed
        
        # Thống kê theo resource
        resource_counts = {}
        for log in self._logs:
            resource = log['resource']
            resource_counts[resource] = resource_counts.get(resource, 0) + 1
        
        return {
            'total_logs': total,
            'allowed': allowed,
            'denied': denied,
            'by_resource': resource_counts,
            'top_resources': sorted(resource_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        }
    
    def clear(self):
        \"\"\"Xóa log\"\"\"
        self._logs = []
        self.logger.info("Access logs cleared")
