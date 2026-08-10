\"\"\"
DOCUMENT CLASSIFIER - Phan loai tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class DocumentClassifier:
    \"\"\"Phân loại tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._categories = {
            'technical': ['code', 'api', 'system', 'technical', 'database', 'server'],
            'business': ['business', 'strategy', 'market', 'customer', 'sales', 'product'],
            'legal': ['law', 'contract', 'policy', 'regulation', 'compliance', 'legal'],
            'medical': ['patient', 'doctor', 'hospital', 'diagnosis', 'treatment', 'medical'],
            'financial': ['finance', 'money', 'bank', 'investment', 'stock', 'account'],
            'educational': ['education', 'school', 'learning', 'student', 'teacher', 'course']
        }
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DocumentClassifier initialized")
        return True
    
    def classify(self, text: str) -> Dict:
        \"\"\"Phân loại tài liệu\"\"\"
        scores = {}
        
        for category, keywords in self._categories.items():
            score = 0
            for keyword in keywords:
                if keyword.lower() in text.lower():
                    score += 1
            scores[category] = score
        
        # Tìm category cao nhất
        max_score = max(scores.values()) if scores else 0
        categories = [cat for cat, score in scores.items() if score == max_score and score > 0]
        
        if not categories:
            categories = ['general']
        
        return {
            'category': categories[0],
            'confidence': max_score / max(len(self._categories), 1),
            'scores': scores,
            'matched_keywords': sum(1 for score in scores.values() if score > 0)
        }
    
    def get_categories(self) -> List[str]:
        \"\"\"Lấy danh sách categories\"\"\"
        return list(self._categories.keys())
    
    def add_category(self, name: str, keywords: List[str]) -> bool:
        \"\"\"Thêm category\"\"\"
        if name in self._categories:
            return False
        
        self._categories[name] = keywords
        self.logger.info(f"Category added: {name}")
        return True
