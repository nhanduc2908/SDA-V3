\"\"\"
TREND ANALYZER - Phan tich xu huong
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class TrendAnalyzer:
    \"\"\"Phân tích xu hướng\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TrendAnalyzer initialized")
        return True
    
    def analyze(self, data: List[Dict]) -> Dict:
        \"\"\"Phân tích xu hướng\"\"\"
        if not data:
            return {'error': 'No data'}
        
        values = [item.get('value', 0) for item in data]
        timestamps = [item.get('timestamp', '') for item in data]
        
        # Tính xu hướng
        trend = self._calculate_trend(values)
        
        # Dự báo
        forecast = self._forecast(values)
        
        return {
            'trend': trend,
            'forecast': forecast,
            'data_points': len(data),
            'min_value': min(values) if values else 0,
            'max_value': max(values) if values else 0,
            'avg_value': sum(values) / len(values) if values else 0
        }
    
    def _calculate_trend(self, values: List[float]) -> Dict:
        \"\"\"Tính xu hướng\"\"\"
        if len(values) < 2:
            return {'direction': 'stable', 'change': 0}
        
        first = values[0]
        last = values[-1]
        change = ((last - first) / first) * 100 if first != 0 else 0
        
        if change > 5:
            direction = 'up'
        elif change < -5:
            direction = 'down'
        else:
            direction = 'stable'
        
        return {
            'direction': direction,
            'change': change,
            'first_value': first,
            'last_value': last
        }
    
    def _forecast(self, values: List[float], steps: int = 3) -> List[float]:
        \"\"\"Dự báo\"\"\"
        if len(values) < 2:
            return []
        
        # Đơn giản: dùng moving average
        window = min(3, len(values))
        avg = sum(values[-window:]) / window
        
        forecast = []
        for i in range(steps):
            forecast.append(avg + (i + 1) * 0.5)  # Đơn giản hóa
        
        return forecast
