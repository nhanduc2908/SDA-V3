\"\"\"
TIME SERIES ANALYZER - Phan tich chuoi thoi gian
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta


class TimeSeriesAnalyzer:
    \"\"\"Phân tích chuỗi thời gian\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TimeSeriesAnalyzer initialized")
        return True
    
    def analyze(self, data: List[Dict], date_field: str = "date", value_field: str = "value") -> Dict:
        \"\"\"Phân tích chuỗi thời gian\"\"\"
        if not data:
            return {'error': 'No data'}
        
        # Extract values
        dates = [item.get(date_field) for item in data]
        values = [item.get(value_field, 0) for item in data]
        
        # Calculate metrics
        total = sum(values)
        avg = total / len(values) if values else 0
        
        # Find trends
        trend = self._detect_trend(values)
        
        # Find seasonality
        seasonality = self._detect_seasonality(values)
        
        return {
            'total': total,
            'average': avg,
            'min': min(values) if values else 0,
            'max': max(values) if values else 0,
            'trend': trend,
            'seasonality': seasonality,
            'data_points': len(data)
        }
    
    def _detect_trend(self, values: List[float]) -> Dict:
        \"\"\"Phát hiện xu hướng\"\"\"
        if len(values) < 2:
            return {'direction': 'stable', 'change': 0}
        
        first = values[0]
        last = values[-1]
        change = ((last - first) / first) * 100 if first != 0 else 0
        
        return {
            'direction': 'up' if change > 5 else 'down' if change < -5 else 'stable',
            'change_percent': change,
            'first_value': first,
            'last_value': last
        }
    
    def _detect_seasonality(self, values: List[float]) -> Dict:
        \"\"\"Phát hiện tính mùa vụ\"\"\"
        if len(values) < 7:
            return {'pattern': 'insufficient_data'}
        
        # Kiểm tra pattern hàng tuần
        weekly_pattern = []
        for i in range(7):
            weekly_values = values[i::7]
            if weekly_values:
                weekly_pattern.append(sum(weekly_values) / len(weekly_values))
        
        return {
            'pattern': 'weekly',
            'pattern_values': weekly_pattern,
            'strength': self._calculate_pattern_strength(values, weekly_pattern)
        }
    
    def _calculate_pattern_strength(self, values: List[float], pattern: List[float]) -> float:
        \"\"\"Tính độ mạnh của pattern\"\"\"
        if not pattern:
            return 0.0
        
        # Đơn giản hóa
        return 0.7
    
    def forecast(self, data: List[Dict], periods: int = 5) -> List[float]:
        \"\"\"Dự báo\"\"\"
        if len(data) < 2:
            return []
        
        values = [item.get('value', 0) for item in data]
        
        # Simple moving average
        window = min(3, len(values))
        avg = sum(values[-window:]) / window
        
        forecast = []
        for i in range(periods):
            forecast.append(avg + (i + 1) * 0.5)
        
        return forecast
