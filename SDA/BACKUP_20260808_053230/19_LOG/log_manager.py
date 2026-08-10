\"\"\"
LOG MANAGER - Quan ly log trung tam
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime, timedelta
from ..utils.singleton import Singleton


class LogManager(metaclass=Singleton):
    \"\"\"Quản lý log tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._logs = []
        self._sources = {}
        self._index = {}
        self._storage = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Log Manager\"\"\"
        try:
            from .log_collector import LogCollector
            from .log_processor import LogProcessor
            from .log_storage import LogStorage
            from .log_analyzer import LogAnalyzer
            
            self.log_collector = LogCollector()
            self.log_processor = LogProcessor()
            self.log_storage = LogStorage()
            self.log_analyzer = LogAnalyzer()
            
            self.log_collector.initialize()
            self.log_processor.initialize()
            self.log_storage.initialize()
            self.log_analyzer.initialize()
            
            self._load_default_sources()
            self._initialized = True
            self.logger.info("Log Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Log Manager: {e}")
            return False
    
    def _load_default_sources(self):
        \"\"\"Tải nguồn log mặc định\"\"\"
        from .models.log_source import LogSource
        
        default_sources = [
            {
                'name': 'system',
                'type': 'system',
                'description': 'System logs',
                'is_active': True
            },
            {
                'name': 'application',
                'type': 'application',
                'description': 'Application logs',
                'is_active': True
            },
            {
                'name': 'api_gateway',
                'type': 'api',
                'description': 'API Gateway logs',
                'is_active': True
            },
            {
                'name': 'database',
                'type': 'database',
                'description': 'Database logs',
                'is_active': True
            },
            {
                'name': 'security',
                'type': 'security',
                'description': 'Security logs',
                'is_active': True
            }
        ]
        
        for source_data in default_sources:
            source = LogSource(**source_data)
            self._sources[source.name] = source
    
    def log(self, level: str, message: str, source: str = "system", 
            data: Dict = None, **kwargs) -> bool:
        \"\"\"Ghi log\"\"\"
        try:
            from .models.log_entry import LogEntry
            from .models.log_level import LogLevel
            
            entry = LogEntry(
                level=LogLevel(level.upper()),
                message=message,
                source=source,
                data=data or {},
                **kwargs
            )
            
            self._logs.append(entry)
            
            # Index cho tìm kiếm
            self._index_log(entry)
            
            # Lưu vào storage
            self.log_storage.save(entry)
            
            # Analyze
            self.log_analyzer.analyze(entry)
            
            self.logger.debug(f"Log entry: {level} - {message}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to log: {e}")
            return False
    
    def _index_log(self, entry: LogEntry):
        \"\"\"Index log cho tìm kiếm\"\"\"
        key = entry.timestamp.strftime("%Y-%m-%d")
        if key not in self._index:
            self._index[key] = []
        self._index[key].append(entry)
    
    def get_logs(self, filters: Dict = None, limit: int = 100) -> List[Dict]:
        \"\"\"Lấy logs\"\"\"
        logs = self._logs
        
        if filters:
            if filters.get('level'):
                logs = [l for l in logs if l.level == filters['level']]
            if filters.get('source'):
                logs = [l for l in logs if l.source == filters['source']]
            if filters.get('username'):
                logs = [l for l in logs if l.username == filters['username']]
            if filters.get('from_date'):
                from_date = datetime.fromisoformat(filters['from_date'])
                logs = [l for l in logs if l.timestamp >= from_date]
            if filters.get('to_date'):
                to_date = datetime.fromisoformat(filters['to_date'])
                logs = [l for l in logs if l.timestamp <= to_date]
            if filters.get('message'):
                keyword = filters['message'].lower()
                logs = [l for l in logs if keyword in l.message.lower()]
        
        return [l.dict() for l in logs[-limit:]]
    
    def get_sources(self) -> List[Dict]:
        \"\"\"Lấy danh sách nguồn log\"\"\"
        return [s.dict() for s in self._sources.values()]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._logs)
        
        # Thống kê theo level
        level_counts = {}
        for log in self._logs:
            level = log.level
            level_counts[level] = level_counts.get(level, 0) + 1
        
        # Thống kê theo nguồn
        source_counts = {}
        for log in self._logs:
            source = log.source
            source_counts[source] = source_counts.get(source, 0) + 1
        
        # Thống kê theo ngày
        daily_counts = {}
        for log in self._logs:
            date = log.timestamp.strftime("%Y-%m-%d")
            daily_counts[date] = daily_counts.get(date, 0) + 1
        
        return {
            'total_logs': total,
            'by_level': level_counts,
            'by_source': source_counts,
            'by_date': daily_counts,
            'active_sources': len([s for s in self._sources.values() if s.is_active])
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'log_manager': self._initialized,
            'log_collector': hasattr(self, 'log_collector'),
            'log_processor': hasattr(self, 'log_processor'),
            'log_storage': hasattr(self, 'log_storage'),
            'log_analyzer': hasattr(self, 'log_analyzer')
        }
