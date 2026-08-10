\"\"\"
KNOWLEDGE BASE - Co so tri thuc
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class KnowledgeBase:
    \"\"\"Cơ sở tri thức\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._knowledge = {}
        self._index = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("KnowledgeBase initialized")
        return True
    
    def add_knowledge(self, knowledge_id: str, data: Dict) -> bool:
        \"\"\"Thêm tri thức\"\"\"
        self._knowledge[knowledge_id] = {
            **data,
            'id': knowledge_id,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        
        self._index_knowledge(knowledge_id, data)
        self.logger.info(f"Knowledge added: {knowledge_id}")
        return True
    
    def _index_knowledge(self, knowledge_id: str, data: Dict):
        \"\"\"Index tri thức\"\"\"
        keywords = []
        if 'title' in data:
            keywords.extend(data['title'].split())
        if 'content' in data:
            keywords.extend(data['content'].split())
        if 'tags' in data:
            keywords.extend(data['tags'])
        
        for keyword in keywords:
            if keyword not in self._index:
                self._index[keyword] = []
            if knowledge_id not in self._index[keyword]:
                self._index[keyword].append(knowledge_id)
    
    def search(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm tri thức\"\"\"
        keywords = query.split()
        results = []
        
        for keyword in keywords:
            if keyword in self._index:
                for knowledge_id in self._index[keyword]:
                    if knowledge_id in self._knowledge:
                        results.append(self._knowledge[knowledge_id])
        
        # Loại bỏ trùng lặp
        seen = set()
        unique_results = []
        for item in results:
            if item['id'] not in seen:
                seen.add(item['id'])
                unique_results.append(item)
        
        return unique_results
    
    def get_knowledge(self, knowledge_id: str) -> Optional[Dict]:
        \"\"\"Lấy tri thức\"\"\"
        return self._knowledge.get(knowledge_id)
    
    def get_all_knowledge(self) -> List[Dict]:
        \"\"\"Lấy tất cả tri thức\"\"\"
        return list(self._knowledge.values())
    
    def update_knowledge(self, knowledge_id: str, data: Dict) -> bool:
        \"\"\"Cập nhật tri thức\"\"\"
        if knowledge_id not in self._knowledge:
            return False
        
        self._knowledge[knowledge_id].update(data)
        self._knowledge[knowledge_id]['updated_at'] = datetime.now().isoformat()
        self.logger.info(f"Knowledge updated: {knowledge_id}")
        return True
    
    def delete_knowledge(self, knowledge_id: str) -> bool:
        \"\"\"Xóa tri thức\"\"\"
        if knowledge_id in self._knowledge:
            del self._knowledge[knowledge_id]
            # Xóa khỏi index
            for keyword in list(self._index.keys()):
                if knowledge_id in self._index[keyword]:
                    self._index[keyword].remove(knowledge_id)
                    if not self._index[keyword]:
                        del self._index[keyword]
            
            self.logger.info(f"Knowledge deleted: {knowledge_id}")
            return True
        return False
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        total_knowledge = len(self._knowledge)
        total_keywords = len(self._index)
        
        return {
            'total_knowledge': total_knowledge,
            'total_keywords': total_keywords,
            'avg_keywords_per_knowledge': total_keywords / total_knowledge if total_knowledge > 0 else 0
        }
