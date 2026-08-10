\"\"\"
AUTOCOMPLETE - Tu dong hoan thanh
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class Autocomplete:
    \"\"\"Tự động hoàn thành\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._suggestions = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("Autocomplete initialized")
        return True
    
    def suggest(self, prefix: str, limit: int = 5) -> List[str]:
        \"\"\"Gợi ý tự động hoàn thành\"\"\"
        prefix = prefix.lower()
        suggestions = []
        
        for term in self._suggestions:
            if term.startswith(prefix):
                suggestions.append(term)
        
        # Sắp xếp theo tần suất
        suggestions.sort(key=lambda x: self._suggestions.get(x, 0), reverse=True)
        
        return suggestions[:limit]
    
    def add_term(self, term: str) -> bool:
        \"\"\"Thêm term vào autocomplete\"\"\"
        term = term.lower()
        if term in self._suggestions:
            self._suggestions[term] += 1
        else:
            self._suggestions[term] = 1
        
        self.logger.info(f"Term added to autocomplete: {term}")
        return True
    
    def remove_term(self, term: str) -> bool:
        \"\"\"Xóa term\"\"\"
        if term in self._suggestions:
            del self._suggestions[term]
            self.logger.info(f"Term removed: {term}")
            return True
        return False
    
    def get_suggestions(self, term: str = None) -> Dict:
        \"\"\"Lấy danh sách suggestions\"\"\"
        if term:
            return {term: self._suggestions.get(term, 0)}
        return self._suggestions
    
    def get_stats(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_terms': len(self._suggestions),
            'most_suggested': max(self._suggestions.items(), key=lambda x: x[1]) if self._suggestions else None
        }
