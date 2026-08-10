\"\"\"
FUZZY SEARCH - Tim kiem mo
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class FuzzySearch:
    \"\"\"Tìm kiếm mờ\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FuzzySearch initialized")
        return True
    
    def search(self, query: str, terms: List[str], max_distance: int = 1) -> List[Dict]:
        \"\"\"Tìm kiếm mờ\"\"\"
        results = []
        
        for term in terms:
            distance = self._levenshtein_distance(query, term)
            if distance <= max_distance:
                results.append({
                    'term': term,
                    'distance': distance,
                    'similarity': 1 - (distance / max(len(query), len(term)))
                })
        
        results.sort(key=lambda x: x['similarity'], reverse=True)
        return results
    
    def _levenshtein_distance(self, s1: str, s2: str) -> int:
        \"\"\"Tính khoảng cách Levenshtein\"\"\"
        if len(s1) < len(s2):
            return self._levenshtein_distance(s2, s1)
        
        if len(s2) == 0:
            return len(s1)
        
        previous_row = range(len(s2) + 1)
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        
        return previous_row[-1]
    
    def suggest_corrections(self, query: str, terms: List[str]) -> List[str]:
        \"\"\"Gợi ý sửa lỗi\"\"\"
        results = self.search(query, terms, 2)
        return [r['term'] for r in results if r['similarity'] > 0.7][:5]
