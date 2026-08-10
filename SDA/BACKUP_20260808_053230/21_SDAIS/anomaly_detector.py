\"\"\"
ANOMALY DETECTOR - Phat hien bat thuong
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import numpy as np


class AnomalyDetector:
    \"\"\"Phát hiện bất thường\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._threshold = 2.0
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("AnomalyDetector initialized")
        return True
    
    def detect(self, data: List[float]) -> Dict:
        \"\"\"Phát hiện bất thường\"\"\"
        if not data:
            return {'anomalies': [], 'count': 0}
        
        mean = sum(data) / len(data)
        std = self._calculate_std(data, mean)
        
        anomalies = []
        for i, value in enumerate(data):
            if abs(value - mean) > self._threshold * std:
                anomalies.append({
                    'index': i,
                    'value': value,
                    'deviation': abs(value - mean) / std if std > 0 else 0,
                    'z_score': (value - mean) / std if std > 0 else 0
                })
        
        return {
            'anomalies': anomalies,
            'count': len(anomalies),
            'total_points': len(data),
            'mean': mean,
            'std': std,
            'threshold': self._threshold
        }
    
    def _calculate_std(self, data: List[float], mean: float) -> float:
        \"\"\"Tính độ lệch chuẩn\"\"\"
        variance = sum((x - mean) ** 2 for x in data) / len(data)
        return variance ** 0.5
    
    def set_threshold(self, threshold: float):
        \"\"\"Set ngưỡng\"\"\"
        self._threshold = threshold
    
    def get_threshold(self) -> float:
        \"\"\"Lấy ngưỡng\"\"\"
        return self._threshold
