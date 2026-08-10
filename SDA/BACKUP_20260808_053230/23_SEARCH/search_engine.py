\"\"\"
SEARCH ENGINE - Engine tim kiem
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class SearchEngine:
    \"\"\"Search Engine\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._index = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("SearchEngine initialized")
        return True
    
    def search(self, query: Dict) -> Dict:
        \"\"\"Thực hiện tìm kiếm\"\"\"
        text = query.get('text', '').lower()
        filters = query.get('filters', {})
        limit = query.get('limit', 10)
        offset = query.get('offset', 0)
        fuzzy = query.get('fuzzy', False)
        
        results = []
        
        # Tìm kiếm trong index
        for doc_id, doc in self._index.items():
            # Kiểm tra filters
            if filters:
                if not self._match_filters(doc, filters):
                    continue
            
            # Kiểm tra text
            score = self._calculate_score(doc, text, fuzzy)
            if score > 0:
                results.append({
                    'id': doc_id,
                    'title': doc.get('title', ''),
                    'content': doc.get('content', '')[:200],
                    'score': score
                })
        
        # Sắp xếp theo score
        results.sort(key=lambda x: x['score'], reverse=True)
        
        # Phân trang
        total = len(results)
        results = results[offset:offset + limit]
        
        return {
            'total': total,
            'results': results,
            'took_ms': 10
        }
    
    def _match_filters(self, doc: Dict, filters: Dict) -> bool:
        \"\"\"Kiểm tra filters\"\"\"
        for key, value in filters.items():
            if key not in doc:
                return False
            if doc[key] != value:
                return False
        return True
    
    def _calculate_score(self, doc: Dict, text: str, fuzzy: bool) -> float:
        \"\"\"Tính điểm liên quan\"\"\"
        score = 0.0
        
        # Tìm kiếm trong title
        title = doc.get('title', '').lower()
        if text in title:
            score += 10
        
        # Tìm kiếm trong content
        content = doc.get('content', '').lower()
        occurrences = content.count(text)
        score += occurrences * 2
        
        # Tìm kiếm trong tags
        tags = doc.get('tags', [])
        for tag in tags:
            if text in tag.lower():
                score += 3
        
        # Fuzzy search
        if fuzzy and score == 0:
            for word in text.split():
                if word in content or word in title:
                    score += 1
        
        return score
    
    def index_document(self, doc_id: str, document: Dict) -> bool:
        \"\"\"Index tài liệu\"\"\"
        self._index[doc_id] = document
        self.logger.info(f"Document indexed: {doc_id}")
        return True
    
    def delete_document(self, doc_id: str) -> bool:
        \"\"\"Xóa tài liệu\"\"\"
        if doc_id in self._index:
            del self._index[doc_id]
            self.logger.info(f"Document deleted: {doc_id}")
            return True
        return False
    
    def clear_index(self) -> bool:
        \"\"\"Xóa toàn bộ index\"\"\"
        self._index = {}
        self.logger.info("Index cleared")
        return True
    
    def get_index_size(self) -> int:
        \"\"\"Lấy số lượng tài liệu trong index\"\"\"
        return len(self._index)
