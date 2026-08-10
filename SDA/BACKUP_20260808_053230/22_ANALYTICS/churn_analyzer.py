\"\"\"
CHURN ANALYZER - Phan tich roi bo
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class ChurnAnalyzer:
    \"\"\"Phân tích rời bỏ\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._churn_data = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ChurnAnalyzer initialized")
        return True
    
    def analyze(self, churned_users: List[Dict], total_users: int) -> Dict:
        \"\"\"Phân tích rời bỏ\"\"\"
        if total_users == 0:
            return {'error': 'No users'}
        
        churn_count = len(churned_users)
        churn_rate = (churn_count / total_users) * 100
        
        # Phân tích lý do
        reasons = {}
        for user in churned_users:
            reason = user.get('reason', 'unknown')
            reasons[reason] = reasons.get(reason, 0) + 1
        
        return {
            'churn_count': churn_count,
            'churn_rate': churn_rate,
            'reasons': reasons,
            'total_users': total_users
        }
    
    def predict_churn_risk(self, users: List[Dict]) -> List[Dict]:
        \"\"\"Dự đoán rủi ro rời bỏ\"\"\"
        results = []
        
        for user in users:
            risk_score = 0
            # Dựa trên activity
            days_inactive = user.get('days_inactive', 0)
            login_count = user.get('login_count', 0)
            
            if days_inactive > 30:
                risk_score += 50
            elif days_inactive > 14:
                risk_score += 30
            
            if login_count < 5:
                risk_score += 20
            
            results.append({
                'user_id': user.get('user_id'),
                'risk_score': min(risk_score, 100),
                'risk_level': self._get_risk_level(risk_score)
            })
        
        return results
    
    def _get_risk_level(self, score: int) -> str:
        \"\"\"Xác định mức độ rủi ro\"\"\"
        if score >= 70:
            return 'high'
        elif score >= 40:
            return 'medium'
        else:
            return 'low'
