\"\"\"
COHORT ANALYZER - Phan tich cohort
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta


class CohortAnalyzer:
    \"\"\"Phân tích cohort\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("CohortAnalyzer initialized")
        return True
    
    def analyze(self, cohorts: List[Dict]) -> Dict:
        \"\"\"Phân tích cohort\"\"\"
        if not cohorts:
            return {'error': 'No cohorts'}
        
        results = []
        for cohort in cohorts:
            name = cohort.get('name', 'Cohort')
            users = cohort.get('users', 0)
            retention = cohort.get('retention', [])
            
            results.append({
                'name': name,
                'users': users,
                'retention_rates': retention,
                'avg_retention': sum(retention) / len(retention) if retention else 0
            })
        
        return {
            'cohorts': results,
            'total_cohorts': len(results)
        }
    
    def calculate_retention(self, data: List[Dict]) -> List[float]:
        \"\"\"Tính tỷ lệ giữ chân\"\"\"
        # Đơn giản hóa
        return [0.9, 0.8, 0.7, 0.6, 0.5]
    
    def get_cohort_summary(self, cohorts: List[Dict]) -> Dict:
        \"\"\"Lấy tóm tắt cohort\"\"\"
        analysis = self.analyze(cohorts)
        cohorts_data = analysis.get('cohorts', [])
        
        total_users = sum(c.get('users', 0) for c in cohorts_data)
        avg_retention = sum(c.get('avg_retention', 0) for c in cohorts_data) / len(cohorts_data) if cohorts_data else 0
        
        return {
            'total_users': total_users,
            'avg_retention': avg_retention,
            'total_cohorts': len(cohorts_data)
        }
