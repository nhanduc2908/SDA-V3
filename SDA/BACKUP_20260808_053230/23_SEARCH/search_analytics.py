\"\"\"
SEARCH ANALYTICS - Phan tich tim kiem
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta


class SearchAnalytics:
    \"\"\"Phân tích tìm kiếm\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._search_logs = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("SearchAnalytics initialized")
        return True
    
    def log_search(self, query: str, results_count: int, took_ms: int) -> bool:
        \"\"\"Ghi log tìm kiếm\"\"\"
        self._search_logs.append({
            'query': query,
            'results_count': results_count,
            'took_ms': took_ms,
            'timestamp': datetime.now().isoformat()
        })
        return True
    
    def get_popular_searches(self, days: int = 7, limit: int = 10) -> List[Dict]:
        \"\"\"Lấy các tìm kiếm phổ biến\"\"\"
        cutoff = datetime.now() - timedelta(days=days)
        
        queries = {}
        for log in self._search_logs:
            log_time = datetime.fromisoformat(log['timestamp'])
            if log_time >= cutoff:
                query = log['query']
                queries[query] = queries.get(query, 0) + 1
        
        # Sắp xếp theo tần suất
        sorted_queries = sorted(queries.items(), key=lambda x: x[1], reverse=True)
        
        return [
            {'query': q, 'count': c}
            for q, c in sorted_queries[:limit]
        ]
    
    def get_search_stats(self, days: int = 7) -> Dict:
        \"\"\"Lấy thống kê tìm kiếm\"\"\"
        cutoff = datetime.now() - timedelta(days=days)
        
        logs = [
            log for log in self._search_logs
            if datetime.fromisoformat(log['timestamp']) >= cutoff
        ]
        
        if not logs:
            return {'total_searches': 0}
        
        avg_results = sum(log['results_count'] for log in logs) / len(logs)
        avg_time = sum(log['took_ms'] for log in logs) / len(logs)
        
        return {
            'total_searches': len(logs),
            'average_results': avg_results,
            'average_time_ms': avg_time,
            'unique_queries': len(set(log['query'] for log in logs)),
            'popular_queries': self.get_popular_searches(days, 5)
        }
    
    def get_stats(self) -> Dict:
        \"\"\"Lấy thống kê tổng quát\"\"\"
        return {
            'total_search_logs': len(self._search_logs),
            'unique_queries': len(set(log['query'] for log in self._search_logs))
        }
