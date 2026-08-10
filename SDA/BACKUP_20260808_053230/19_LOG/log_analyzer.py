\"\"\"
LOG ANALYZER - Phan tich log
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta
import re


class LogAnalyzer:
    \"\"\"Phân tích log\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._patterns = {}
        self._stats = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_patterns()
        self._initialized = True
        self.logger.info("LogAnalyzer initialized")
        return True
    
    def _load_patterns(self):
        \"\"\"Tải patterns\"\"\"
        self._patterns = {
            'error': r'(error|exception|failed|failure)',
            'warning': r'(warning|warn)',
            'login': r'(login|authentication|auth)',
            'security': r'(security|attack|malicious|unauthorized)',
            'performance': r'(performance|slow|timeout|latency)',
            'database': r'(database|sql|query|connection)',
            'api': r'(api|endpoint|request|response)'
        }
    
    def analyze(self, log_entry) -> Dict[str, Any]:
        \"\"\"Phân tích log entry\"\"\"
        results = {
            'categories': [],
            'patterns': [],
            'anomalies': []
        }
        
        # Kiểm tra patterns
        for name, pattern in self._patterns.items():
            if re.search(pattern, log_entry.message, re.IGNORECASE):
                results['patterns'].append(name)
                self._update_stat(name)
        
        # Phân tích level
        if log_entry.level == 'ERROR' or log_entry.level == 'CRITICAL':
            results['anomalies'].append({
                'type': 'high_severity',
                'level': log_entry.level,
                'message': log_entry.message
            })
        
        return results
    
    def _update_stat(self, pattern: str):
        \"\"\"Cập nhật thống kê\"\"\"
        if pattern not in self._stats:
            self._stats[pattern] = 0
        self._stats[pattern] += 1
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'pattern_counts': self._stats,
            'total_analyzed': sum(self._stats.values())
        }
    
    def get_patterns(self) -> Dict[str, str]:
        \"\"\"Lấy patterns\"\"\"
        return self._patterns
