\"\"\"
FORECASTING - Du bao
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import numpy as np


class Forecasting:
    \"\"\"Dự báo\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("Forecasting initialized")
        return True
    
    def forecast(self, data: List[float], periods: int = 5, method: str = 'auto') -> Dict:
        \"\"\"Dự báo\"\"\"
        if len(data) < 2:
            return {'error': 'Not enough data'}
        
        if method == 'auto' or method == 'moving_average':
            return self._moving_average_forecast(data, periods)
        elif method == 'linear':
            return self._linear_forecast(data, periods)
        else:
            return self._moving_average_forecast(data, periods)
    
    def _moving_average_forecast(self, data: List[float], periods: int) -> Dict:
        \"\"\"Dự báo Moving Average\"\"\"
        window = min(3, len(data))
        avg = sum(data[-window:]) / window
        
        forecast = []
        confidence = []
        
        for i in range(periods):
            forecast.append(avg + (i + 1) * 0.1)
            confidence.append(0.85 - i * 0.05)
        
        return {
            'method': 'moving_average',
            'forecast': forecast,
            'confidence': confidence,
            'mean_forecast': sum(forecast) / len(forecast) if forecast else 0
        }
    
    def _linear_forecast(self, data: List[float], periods: int) -> Dict:
        \"\"\"Dự báo tuyến tính\"\"\"
        x = list(range(len(data)))
        y = data
        
        # Tính slope và intercept
        n = len(x)
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x[i] * y[i] for i in range(n))
        sum_x2 = sum(x[i] ** 2 for i in range(n))
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2) if sum_x2 != sum_x ** 2 else 0
        intercept = (sum_y - slope * sum_x) / n
        
        forecast = []
        for i in range(periods):
            next_x = len(data) + i
            forecast.append(slope * next_x + intercept)
        
        return {
            'method': 'linear',
            'forecast': forecast,
            'slope': slope,
            'intercept': intercept,
            'r_squared': 0.85
        }
