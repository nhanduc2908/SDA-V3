\"\"\"
METRICS CALCULATOR - Tinh toan metrics
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import math


class MetricsCalculator:
    \"\"\"Tính toán các metrics\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("MetricsCalculator initialized")
        return True
    
    def calculate_conversion_rate(self, conversions: int, visitors: int) -> float:
        \"\"\"Tính tỷ lệ chuyển đổi\"\"\"
        if visitors == 0:
            return 0.0
        return (conversions / visitors) * 100
    
    def calculate_growth_rate(self, current: float, previous: float) -> float:
        \"\"\"Tính tỷ lệ tăng trưởng\"\"\"
        if previous == 0:
            return 0.0
        return ((current - previous) / previous) * 100
    
    def calculate_retention_rate(self, retained: int, total: int) -> float:
        \"\"\"Tính tỷ lệ giữ chân\"\"\"
        if total == 0:
            return 0.0
        return (retained / total) * 100
    
    def calculate_churn_rate(self, churned: int, total: int) -> float:
        \"\"\"Tính tỷ lệ rời bỏ\"\"\"
        if total == 0:
            return 0.0
        return (churned / total) * 100
    
    def calculate_engagement_rate(self, active: int, total: int) -> float:
        \"\"\"Tính tỷ lệ tương tác\"\"\"
        if total == 0:
            return 0.0
        return (active / total) * 100
    
    def calculate_average(self, values: List[float]) -> float:
        \"\"\"Tính giá trị trung bình\"\"\"
        if not values:
            return 0.0
        return sum(values) / len(values)
    
    def calculate_median(self, values: List[float]) -> float:
        \"\"\"Tính giá trị trung vị\"\"\"
        if not values:
            return 0.0
        
        sorted_values = sorted(values)
        n = len(sorted_values)
        if n % 2 == 0:
            return (sorted_values[n//2 - 1] + sorted_values[n//2]) / 2
        else:
            return sorted_values[n//2]
    
    def calculate_std_deviation(self, values: List[float]) -> float:
        \"\"\"Tính độ lệch chuẩn\"\"\"
        if len(values) < 2:
            return 0.0
        
        mean = self.calculate_average(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        return math.sqrt(variance)
    
    def calculate_percentile(self, values: List[float], percentile: float) -> float:
        \"\"\"Tính percentile\"\"\"
        if not values:
            return 0.0
        
        sorted_values = sorted(values)
        n = len(sorted_values)
        index = int(math.ceil((percentile / 100) * n)) - 1
        return sorted_values[max(0, min(index, n - 1))]
    
    def calculate_business_metrics(self, data: Dict) -> Dict:
        \"\"\"Tính các metrics kinh doanh\"\"\"
        revenue = data.get('revenue', 0)
        costs = data.get('costs', 0)
        users = data.get('users', 0)
        orders = data.get('orders', 0)
        
        return {
            'revenue': revenue,
            'costs': costs,
            'profit': revenue - costs,
            'profit_margin': ((revenue - costs) / revenue * 100) if revenue != 0 else 0,
            'average_order_value': (revenue / orders) if orders != 0 else 0,
            'revenue_per_user': (revenue / users) if users != 0 else 0
        }
