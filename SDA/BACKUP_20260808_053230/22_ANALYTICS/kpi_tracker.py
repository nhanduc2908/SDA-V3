\"\"\"
KPI TRACKER - Theo doi KPI
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta


class KPITracker:
    \"\"\"Theo dõi KPI\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._history = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("KPITracker initialized")
        return True
    
    def track(self, kpi_name: str, value: float, timestamp: datetime = None) -> bool:
        \"\"\"Ghi nhận giá trị KPI\"\"\"
        if not timestamp:
            timestamp = datetime.now()
        
        if kpi_name not in self._history:
            self._history[kpi_name] = []
        
        self._history[kpi_name].append({
            'timestamp': timestamp,
            'value': value
        })
        
        self.logger.info(f"KPI tracked: {kpi_name} = {value}")
        return True
    
    def get_history(self, kpi_name: str, days: int = 30) -> List[Dict]:
        \"\"\"Lấy lịch sử KPI\"\"\"
        if kpi_name not in self._history:
            return []
        
        cutoff = datetime.now() - timedelta(days=days)
        return [
            h for h in self._history[kpi_name]
            if h['timestamp'] >= cutoff
        ]
    
    def get_trend(self, kpi_name: str, days: int = 7) -> Dict:
        \"\"\"Phân tích xu hướng KPI\"\"\"
        history = self.get_history(kpi_name, days)
        
        if len(history) < 2:
            return {'trend': 'insufficient_data'}
        
        values = [h['value'] for h in history]
        first = values[0]
        last = values[-1]
        
        change = ((last - first) / first) * 100 if first != 0 else 0
        
        return {
            'trend': 'up' if change > 5 else 'down' if change < -5 else 'stable',
            'change_percent': change,
            'first_value': first,
            'last_value': last,
            'data_points': len(values)
        }
    
    def get_summary(self, kpi_name: str) -> Dict:
        \"\"\"Lấy tóm tắt KPI\"\"\"
        history = self.get_history(kpi_name, 90)
        
        if not history:
            return {'error': 'No data'}
        
        values = [h['value'] for h in history]
        
        return {
            'current': values[-1] if values else 0,
            'average': sum(values) / len(values) if values else 0,
            'max': max(values) if values else 0,
            'min': min(values) if values else 0,
            'data_points': len(values),
            'trend': self.get_trend(kpi_name)
        }
    
    def get_all_summaries(self) -> Dict:
        \"\"\"Lấy tóm tắt tất cả KPI\"\"\"
        summaries = {}
        for kpi_name in self._history:
            summaries[kpi_name] = self.get_summary(kpi_name)
        return summaries
