\"\"\"
DOCUMENT SEARCH - Tim kiem tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class DocumentSearch:
    \"\"\"Tìm kiếm tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._index = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DocumentSearch initialized")
        return True
    
    def index_document(self, doc: Dict) -> bool:
        \"\"\"Index tài liệu\"\"\"
        doc_id = doc.get('id')
        if not doc_id:
            return False
        
        self._index[doc_id] = {
            'id': doc_id,
            'name': doc.get('name', '').lower(),
            'title': doc.get('title', '').lower(),
            'description': doc.get('description', '').lower() if doc.get('description') else '',
            'tags': [t.lower() for t in doc.get('tags', [])],
            'categories': [c.lower() for c in doc.get('categories', [])],
            'content': doc.get('content', '').lower() if doc.get('content') else '',
            'metadata': doc.get('metadata', {})
        }
        
        self.logger.info(f"Document indexed: {doc_id}")
        return True
    
    def search(self, query: str, filters: Dict = None) -> List[Dict]:
        \"\"\"Tìm kiếm\"\"\"
        query = query.lower()
        results = []
        
        for doc_id, doc in self._index.items():
            score = 0
            
            # Tìm kiếm trong name
            if query in doc['name']:
                score += 5
            
            # Tìm kiếm trong title
            if query in doc['title']:
                score += 4
            
            # Tìm kiếm trong description
            if query in doc['description']:
                score += 2
            
            # Tìm kiếm trong tags
            for tag in doc['tags']:
                if query in tag:
                    score += 3
            
            # Tìm kiếm trong content
            if query in doc['content']:
                score += 1
            
            # Kiểm tra filters
            if filters:
                matched = True
                for key, value in filters.items():
                    if key == 'tags':
                        if not any(t in doc['tags'] for t in value):
                            matched = False
                            break
                    elif key == 'categories':
                        if doc['categories'] and not any(c in doc['categories'] for c in value):
                            matched = False
                            break
                    elif key in doc:
                        if doc[key] != value:
                            matched = False
                            break
                
                if not matched:
                    continue
            
            if score > 0:
                results.append({
                    'id': doc_id,
                    'name': doc['name'],
                    'title': doc['title'],
                    'score': score
                })
        
        # Sắp xếp theo score
        results.sort(key=lambda x: x['score'], reverse=True)
        return results
    
    def get_index_size(self) -> int:
        \"\"\"Lấy kích thước index\"\"\"
        return len(self._index)
    
    def clear_index(self) -> bool:
        \"\"\"Xóa index\"\"\"
        self._index = {}
        self.logger.info("Index cleared")
        return True
