\"\"\"
FUNNEL ANALYZER - Phan tich funnel
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class FunnelAnalyzer:
    \"\"\"Phân tích funnel\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FunnelAnalyzer initialized")
        return True
    
    def analyze(self, stages: List[Dict]) -> Dict:
        \"\"\"Phân tích funnel\"\"\"
        if not stages:
            return {'error': 'No stages'}
        
        # Tính toán conversion
        results = []
        previous_count = None
        
        for i, stage in enumerate(stages):
            count = stage.get('count', 0)
            name = stage.get('name', f'Stage {i+1}')
            
            if previous_count is not None:
                conversion_rate = (count / previous_count) * 100 if previous_count > 0 else 0
            else:
                conversion_rate = 100.0
            
            results.append({
                'name': name,
                'count': count,
                'conversion_rate': conversion_rate
            })
            
            previous_count = count
        
        # Tổng conversion
        total_conversion = (results[-1]['count'] / results[0]['count']) * 100 if results and results[0]['count'] > 0 else 0
        
        return {
            'stages': results,
            'total_conversion': total_conversion,
            'drop_off': 100 - total_conversion
        }
    
    def identify_bottlenecks(self, stages: List[Dict]) -> List[Dict]:
        \"\"\"Xác định điểm nghẽn\"\"\"
        analysis = self.analyze(stages)
        stages = analysis.get('stages', [])
        
        bottlenecks = []
        for i in range(1, len(stages)):
            if stages[i]['conversion_rate'] < 50:
                bottlenecks.append({
                    'stage': stages[i]['name'],
                    'conversion_rate': stages[i]['conversion_rate'],
                    'drop_off': 100 - stages[i]['conversion_rate']
                })
        
        return bottlenecks
