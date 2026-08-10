\"\"\"
STOPWORD MANAGER - Quan ly stopword
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class StopwordManager:
    \"\"\"Quản lý stopword\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._stopwords = set()
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_stopwords()
        self._initialized = True
        self.logger.info("StopwordManager initialized")
        return True
    
    def _load_default_stopwords(self):
        \"\"\"Tải stopwords mặc định\"\"\"
        default_stopwords = [
            'và', 'của', 'để', 'là', 'trong', 'các', 'những', 'một',
            'the', 'of', 'to', 'in', 'for', 'on', 'with', 'at',
            'by', 'from', 'up', 'out', 'as', 'an', 'this', 'that'
        ]
        self._stopwords = set(default_stopwords)
    
    def is_stopword(self, word: str) -> bool:
        \"\"\"Kiểm tra stopword\"\"\"
        return word.lower() in self._stopwords
    
    def remove_stopwords(self, text: str) -> str:
        \"\"\"Loại bỏ stopwords\"\"\"
        words = text.split()
        filtered = [w for w in words if not self.is_stopword(w)]
        return ' '.join(filtered)
    
    def add_stopword(self, word: str) -> bool:
        \"\"\"Thêm stopword\"\"\"
        self._stopwords.add(word.lower())
        self.logger.info(f"Stopword added: {word}")
        return True
    
    def remove_stopword(self, word: str) -> bool:
        \"\"\"Xóa stopword\"\"\"
        if word in self._stopwords:
            self._stopwords.remove(word)
            self.logger.info(f"Stopword removed: {word}")
            return True
        return False
    
    def get_stopwords(self) -> List[str]:
        \"\"\"Lấy danh sách stopwords\"\"\"
        return list(self._stopwords)
    
    def get_stats(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_stopwords': len(self._stopwords)
        }
