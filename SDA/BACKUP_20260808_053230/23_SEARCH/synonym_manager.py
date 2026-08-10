\"\"\"
SYNONYM MANAGER - Quan ly tu dong nghia
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class SynonymManager:
    \"\"\"Quản lý từ đồng nghĩa\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._synonyms = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_synonyms()
        self._initialized = True
        self.logger.info("SynonymManager initialized")
        return True
    
    def _load_default_synonyms(self):
        \"\"\"Tải từ đồng nghĩa mặc định\"\"\"
        default_synonyms = {
            'document': ['doc', 'file', 'paper', 'article', 'report'],
            'analytics': ['analysis', 'data', 'insights', 'statistics'],
            'system': ['platform', 'software', 'application', 'tool'],
            'user': ['member', 'account', 'profile', 'person'],
            'search': ['find', 'lookup', 'query', 'discover'],
            'data': ['information', 'content', 'records', 'database'],
            'manage': ['admin', 'control', 'supervise', 'oversee'],
            'security': ['safety', 'protection', 'privacy', 'safe']
        }
        
        self._synonyms = default_synonyms
    
    def get_synonyms(self, word: str) -> List[str]:
        \"\"\"Lấy từ đồng nghĩa\"\"\"
        word = word.lower()
        return self._synonyms.get(word, [])
    
    def expand_query(self, query: str) -> List[str]:
        \"\"\"Mở rộng truy vấn với từ đồng nghĩa\"\"\"
        words = query.split()
        expanded_queries = [query]
        
        for word in words:
            synonyms = self.get_synonyms(word)
            for syn in synonyms:
                expanded_queries.append(query.replace(word, syn))
        
        return expanded_queries
    
    def add_synonym(self, word: str, synonyms: List[str]) -> bool:
        \"\"\"Thêm từ đồng nghĩa\"\"\"
        word = word.lower()
        synonyms = [s.lower() for s in synonyms]
        
        if word in self._synonyms:
            self._synonyms[word].extend(synonyms)
        else:
            self._synonyms[word] = synonyms
        
        self.logger.info(f"Synonyms added for: {word}")
        return True
    
    def remove_synonym(self, word: str) -> bool:
        \"\"\"Xóa từ đồng nghĩa\"\"\"
        if word in self._synonyms:
            del self._synonyms[word]
            self.logger.info(f"Synonyms removed for: {word}")
            return True
        return False
    
    def get_all_synonyms(self) -> Dict:
        \"\"\"Lấy tất cả từ đồng nghĩa\"\"\"
        return self._synonyms
