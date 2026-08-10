\"\"\"
SEARCH MANAGER - Quan ly Search chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class SearchManager(metaclass=Singleton):
    \"\"\"Quản lý Search tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._indices = {}
        self._documents = {}
        self._search_history = []
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Search Manager\"\"\"
        try:
            from .search_engine import SearchEngine
            from .index_manager import IndexManager
            from .query_builder import QueryBuilder
            from .search_analyzer import SearchAnalyzer
            
            self.search_engine = SearchEngine()
            self.index_manager = IndexManager()
            self.query_builder = QueryBuilder()
            self.search_analyzer = SearchAnalyzer()
            
            self.search_engine.initialize()
            self.index_manager.initialize()
            self.query_builder.initialize()
            self.search_analyzer.initialize()
            
            self._load_default_indices()
            self._initialized = True
            self.logger.info("Search Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Search Manager: {e}")
            return False
    
    def _load_default_indices(self):
        \"\"\"Tải indices mặc định\"\"\"
        self._indices = {
            'documents': {
                'name': 'documents',
                'fields': ['title', 'content', 'summary', 'tags'],
                'analyzer': 'vietnamese',
                'settings': {'number_of_shards': 2, 'number_of_replicas': 1}
            },
            'users': {
                'name': 'users',
                'fields': ['username', 'email', 'full_name'],
                'analyzer': 'standard',
                'settings': {'number_of_shards': 1, 'number_of_replicas': 1}
            }
        }
    
    def search(self, query: str, filters: Dict = None, **kwargs) -> Dict:
        \"\"\"Tìm kiếm\"\"\"
        # Xây dựng query
        search_query = self.query_builder.build(
            text=query,
            filters=filters,
            **kwargs
        )
        
        # Thực hiện tìm kiếm
        result = self.search_engine.search(search_query)
        
        # Lưu lịch sử
        self._search_history.append({
            'query': query,
            'timestamp': datetime.now().isoformat(),
            'results': len(result.get('results', []))
        })
        
        self.logger.info(f"Search performed: {query} -> {len(result.get('results', []))} results")
        return result
    
    def index_document(self, document: Dict) -> bool:
        \"\"\"Index tài liệu\"\"\"
        doc_id = document.get('id')
        if not doc_id:
            return False
        
        self._documents[doc_id] = document
        self.logger.info(f"Document indexed: {doc_id}")
        return True
    
    def delete_document(self, doc_id: str) -> bool:
        \"\"\"Xóa tài liệu\"\"\"
        if doc_id in self._documents:
            del self._documents[doc_id]
            self.logger.info(f"Document deleted: {doc_id}")
            return True
        return False
    
    def get_document(self, doc_id: str) -> Optional[Dict]:
        \"\"\"Lấy tài liệu\"\"\"
        return self._documents.get(doc_id)
    
    def get_search_history(self, limit: int = 20) -> List[Dict]:
        \"\"\"Lấy lịch sử tìm kiếm\"\"\"
        return self._search_history[-limit:]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'total_indices': len(self._indices),
            'total_documents': len(self._documents),
            'total_searches': len(self._search_history),
            'indices': list(self._indices.keys())
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'search_manager': self._initialized,
            'search_engine': hasattr(self, 'search_engine'),
            'index_manager': hasattr(self, 'index_manager'),
            'query_builder': hasattr(self, 'query_builder'),
            'search_analyzer': hasattr(self, 'search_analyzer')
        }
