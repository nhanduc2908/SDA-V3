\"\"\"
DBADC MANAGER - Quan ly DBADC chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class DBADCManager(metaclass=Singleton):
    \"\"\"Quản lý DBADC tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._datasets = {}
        self._sources = {}
        self._jobs = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo DBADC Manager\"\"\"
        try:
            from .data_warehouse import DataWarehouse
            from .etl_engine import ETLEngine
            from .data_pipeline import DataPipeline
            from .data_quality import DataQuality
            
            self.data_warehouse = DataWarehouse()
            self.etl_engine = ETLEngine()
            self.data_pipeline = DataPipeline()
            self.data_quality = DataQuality()
            
            self.data_warehouse.initialize()
            self.etl_engine.initialize()
            self.data_pipeline.initialize()
            self.data_quality.initialize()
            
            self._load_default_sources()
            self._load_default_datasets()
            self._initialized = True
            self.logger.info("DBADC Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize DBADC Manager: {e}")
            return False
    
    def _load_default_sources(self):
        \"\"\"Tải nguồn dữ liệu mặc định\"\"\"
        from .models.data_source import DataSource
        
        default_sources = [
            {
                'name': 'postgres_prod',
                'type': 'postgresql',
                'host': 'localhost',
                'port': 5432,
                'database': 'sda_prod',
                'username': 'sda_user',
                'is_active': True
            },
            {
                'name': 'mysql_analytics',
                'type': 'mysql',
                'host': 'localhost',
                'port': 3306,
                'database': 'analytics',
                'username': 'analytics_user',
                'is_active': True
            }
        ]
        
        for source_data in default_sources:
            source = DataSource(**source_data)
            self._sources[source.name] = source
    
    def _load_default_datasets(self):
        \"\"\"Tải datasets mặc định\"\"\"
        from .models.dataset import Dataset
        
        default_datasets = [
            {
                'name': 'user_dimension',
                'schema_name': 'public',
                'table_name': 'dim_users',
                'columns': [
                    {'name': 'user_id', 'type': 'integer'},
                    {'name': 'username', 'type': 'varchar'},
                    {'name': 'email', 'type': 'varchar'},
                    {'name': 'created_at', 'type': 'timestamp'}
                ],
                'is_active': True
            },
            {
                'name': 'fact_transactions',
                'schema_name': 'public',
                'table_name': 'fact_transactions',
                'columns': [
                    {'name': 'transaction_id', 'type': 'integer'},
                    {'name': 'user_id', 'type': 'integer'},
                    {'name': 'amount', 'type': 'decimal'},
                    {'name': 'transaction_date', 'type': 'timestamp'}
                ],
                'is_active': True
            }
        ]
        
        for dataset_data in default_datasets:
            dataset = Dataset(**dataset_data)
            self._datasets[dataset.name] = dataset
    
    def get_sources(self) -> List[Dict]:
        \"\"\"Lấy danh sách nguồn\"\"\"
        return [s.dict() for s in self._sources.values()]
    
    def get_datasets(self) -> List[Dict]:
        \"\"\"Lấy danh sách datasets\"\"\"
        return [d.dict() for d in self._datasets.values()]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_sources = len(self._sources)
        total_datasets = len(self._datasets)
        
        total_records = 0
        for dataset in self._datasets.values():
            total_records += dataset.row_count
        
        return {
            'total_sources': total_sources,
            'active_sources': len([s for s in self._sources.values() if s.is_active]),
            'total_datasets': total_datasets,
            'total_records': total_records,
            'jobs_count': len(self._jobs)
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'dbadc_manager': self._initialized,
            'data_warehouse': hasattr(self, 'data_warehouse'),
            'etl_engine': hasattr(self, 'etl_engine'),
            'data_pipeline': hasattr(self, 'data_pipeline'),
            'data_quality': hasattr(self, 'data_quality')
        }
