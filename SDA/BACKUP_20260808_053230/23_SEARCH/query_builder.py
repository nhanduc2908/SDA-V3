\"\"\"
QUERY BUILDER - Xay dung truy van tim kiem
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from .models.query import Query


class QueryBuilder:
    \"\"\"Xây dựng truy vấn tìm kiếm\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("QueryBuilder initialized")
        return True
    
    def build(self, text: str, filters: Dict = None, **kwargs) -> Dict:
        \"\"\"Xây dựng truy vấn\"\"\"
        query = Query(
            text=text,
            filters=filters or {},
            **kwargs
        )
        
        return {
            'query': query.dict(),
            'text': text,
            'filters': filters,
            'limit': kwargs.get('limit', 10),
            'offset': kwargs.get('offset', 0)
        }
    
    def build_boolean(self, must: List[str], should: List[str] = None, must_not: List[str] = None) -> Dict:
        \"\"\"Xây dựng boolean query\"\"\"
        return {
            'boolean': {
                'must': must,
                'should': should or [],
                'must_not': must_not or []
            }
        }
    
    def build_fuzzy(self, text: str, fuzziness: int = 1) -> Dict:
        \"\"\"Xây dựng fuzzy query\"\"\"
        return {
            'fuzzy': {
                'text': text,
                'fuzziness': fuzziness
            }
        }
    
    def build_range(self, field: str, gte: Any = None, lte: Any = None) -> Dict:
        \"\"\"Xây dựng range query\"\"\"
        return {
            'range': {
                field: {
                    'gte': gte,
                    'lte': lte
                }
            }
        }
    
    def build_wildcard(self, field: str, pattern: str) -> Dict:
        \"\"\"Xây dựng wildcard query\"\"\"
        return {
            'wildcard': {
                field: pattern
            }
        }
    
    def build_phrase(self, text: str, slop: int = 0) -> Dict:
        \"\"\"Xây dựng phrase query\"\"\"
        return {
            'phrase': {
                'text': text,
                'slop': slop
            }
        }
