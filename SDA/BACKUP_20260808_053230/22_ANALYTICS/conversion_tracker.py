\"\"\"
CONVERSION TRACKER - Theo doi chuyen doi
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class ConversionTracker:
    \"\"\"Theo dõi chuyển đổi\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._conversions = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ConversionTracker initialized")
        return True
    
    def track_conversion(self, event: str, user_id: str, value: float = 0) -> bool:
        \"\"\"Ghi nhận chuyển đổi\"\"\"
        if event not in self._conversions:
            self._conversions[event] = []
        
        self._conversions[event].append({
            'user_id': user_id,
            'value': value,
            'timestamp': datetime.now().isoformat()
        })
        
        self.logger.info(f"Conversion tracked: {event} - {user_id}")
        return True
    
    def get_conversions(self, event: str = None) -> Dict:
        \"\"\"Lấy dữ liệu chuyển đổi\"\"\"
        if event:
            return {event: self._conversions.get(event, [])}
        return self._conversions
    
    def get_conversion_rate(self, event: str, total_visitors: int) -> float:
        \"\"\"Tính tỷ lệ chuyển đổi\"\"\"
        conversions = len(self._conversions.get(event, []))
        if total_visitors == 0:
            return 0.0
        return (conversions / total_visitors) * 100
    
    def get_total_conversions(self, event: str = None) -> int:
        \"\"\"Lấy tổng số chuyển đổi\"\"\"
        if event:
            return len(self._conversions.get(event, []))
        
        total = 0
        for conversions in self._conversions.values():
            total += len(conversions)
        return total
