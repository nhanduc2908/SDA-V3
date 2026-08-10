\"\"\"
ETL ENGINE - Engine xu ly ETL
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json


class ETLEngine:
    \"\"\"ETL Engine\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._jobs = {}
        self._history = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_jobs()
        self._initialized = True
        self.logger.info("ETLEngine initialized")
        return True
    
    def _load_default_jobs(self):
        \"\"\"Tải jobs mặc định\"\"\"
        from .models.etl_job import ETLJob
        
        default_jobs = [
            {
                'name': 'sync_users',
                'description': 'Sync users from source to warehouse',
                'source': {'type': 'postgresql', 'table': 'users'},
                'target': {'type': 'data_warehouse', 'table': 'dim_users'},
                'frequency': 'daily',
                'transformations': [
                    {'type': 'clean', 'field': 'email'},
                    {'type': 'convert', 'field': 'created_at', 'format': 'timestamp'}
                ]
            },
            {
                'name': 'aggregate_transactions',
                'description': 'Aggregate daily transactions',
                'source': {'type': 'postgresql', 'table': 'transactions'},
                'target': {'type': 'data_warehouse', 'table': 'daily_stats'},
                'frequency': 'hourly',
                'transformations': [
                    {'type': 'aggregate', 'fields': ['amount'], 'functions': ['sum', 'count']}
                ]
            }
        ]
        
        for job_data in default_jobs:
            job = ETLJob(**job_data)
            self._jobs[job.name] = job
    
    def run_job(self, job_name: str) -> Dict[str, Any]:
        \"\"\"Chạy ETL job\"\"\"
        if job_name not in self._jobs:
            return {'status': 'failed', 'error': 'Job not found'}
        
        job = self._jobs[job_name]
        job.status = 'running'
        job.last_run = datetime.now()
        
        try:
            # Extract
            extracted_data = self._extract(job.source)
            
            # Transform
            transformed_data = self._transform(extracted_data, job.transformations)
            
            # Load
            result = self._load(transformed_data, job.target)
            
            job.status = 'completed'
            job.total_rows = len(transformed_data)
            self._add_history(job.name, 'completed', len(transformed_data))
            
            self.logger.info(f"Job {job_name} completed successfully")
            return {'status': 'completed', 'rows': len(transformed_data), 'result': result}
            
        except Exception as e:
            job.status = 'failed'
            self._add_history(job.name, 'failed', 0, str(e))
            self.logger.error(f"Job {job_name} failed: {e}")
            return {'status': 'failed', 'error': str(e)}
    
    def _extract(self, source: Dict) -> List[Dict]:
        \"\"\"Trích xuất dữ liệu\"\"\"
        # Giả lập trích xuất
        self.logger.info(f"Extracting data from {source.get('table')}")
        return [{'id': 1, 'name': 'test'}, {'id': 2, 'name': 'sample'}]
    
    def _transform(self, data: List[Dict], transformations: List[Dict]) -> List[Dict]:
        \"\"\"Chuyển đổi dữ liệu\"\"\"
        self.logger.info(f"Transforming data with {len(transformations)} transformations")
        # Áp dụng transformations
        for item in data:
            for transform in transformations:
                if transform.get('type') == 'clean':
                    field = transform.get('field')
                    if field in item:
                        item[field] = item[field].strip() if item[field] else ''
                elif transform.get('type') == 'convert':
                    field = transform.get('field')
                    if field in item:
                        # Giả lập convert
                        pass
        return data
    
    def _load(self, data: List[Dict], target: Dict) -> bool:
        \"\"\"Tải dữ liệu\"\"\"
        self.logger.info(f"Loading {len(data)} rows into {target.get('table')}")
        return True
    
    def _add_history(self, job_name: str, status: str, rows: int, error: str = None):
        \"\"\"Thêm lịch sử\"\"\"
        if job_name not in self._history:
            self._history[job_name] = []
        
        self._history[job_name].append({
            'timestamp': datetime.now().isoformat(),
            'status': status,
            'rows': rows,
            'error': error
        })
    
    def get_jobs(self) -> Dict:
        \"\"\"Lấy danh sách jobs\"\"\"
        return {k: v.dict() for k, v in self._jobs.items()}
    
    def get_history(self, job_name: str = None) -> Dict:
        \"\"\"Lấy lịch sử\"\"\"
        if job_name:
            return self._history.get(job_name, [])
        return self._history
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_jobs = len(self._jobs)
        running = sum(1 for j in self._jobs.values() if j.status == 'running')
        completed = sum(1 for j in self._jobs.values() if j.status == 'completed')
        failed = sum(1 for j in self._jobs.values() if j.status == 'failed')
        
        return {
            'total_jobs': total_jobs,
            'running': running,
            'completed': completed,
            'failed': failed,
            'last_run': max((j.last_run for j in self._jobs.values() if j.last_run), default=None)
        }
