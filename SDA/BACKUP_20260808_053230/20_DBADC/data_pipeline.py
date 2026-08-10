\"\"\"
DATA PIPELINE - Duong ong xu ly du lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import threading
import time
from datetime import datetime


class DataPipeline:
    \"\"\"Data Pipeline - Xử lý luồng dữ liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._pipelines = {}
        self._running = False
        self._thread = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_pipelines()
        self._initialized = True
        self.logger.info("DataPipeline initialized")
        return True
    
    def _load_default_pipelines(self):
        \"\"\"Tải pipelines mặc định\"\"\"
        self._pipelines = {
            'batch_processing': {
                'type': 'batch',
                'interval': 3600,  # 1 hour
                'jobs': ['sync_users', 'aggregate_transactions'],
                'is_active': True
            },
            'realtime_processing': {
                'type': 'realtime',
                'interval': 60,  # 1 minute
                'jobs': ['process_realtime_events'],
                'is_active': True
            }
        }
    
    def start(self):
        \"\"\"Bắt đầu pipeline\"\"\"
        if self._running:
            return
        
        self._running = True
        self._thread = threading.Thread(target=self._run_pipelines)
        self._thread.daemon = True
        self._thread.start()
        self.logger.info("DataPipeline started")
    
    def stop(self):
        \"\"\"Dừng pipeline\"\"\"
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        self.logger.info("DataPipeline stopped")
    
    def _run_pipelines(self):
        \"\"\"Chạy pipelines\"\"\"
        while self._running:
            for name, pipeline in self._pipelines.items():
                if pipeline.get('is_active', True):
                    self._process_pipeline(name, pipeline)
            time.sleep(60)  # Check every minute
    
    def _process_pipeline(self, name: str, pipeline: Dict):
        \"\"\"Xử lý pipeline\"\"\"
        self.logger.info(f"Processing pipeline: {name}")
        
        # Process jobs
        for job_name in pipeline.get('jobs', []):
            self._process_job(job_name)
    
    def _process_job(self, job_name: str):
        \"\"\"Xử lý job\"\"\"
        from .etl_engine import ETLEngine
        etl = ETLEngine()
        result = etl.run_job(job_name)
        self.logger.info(f"Job {job_name}: {result.get('status')}")
    
    def add_pipeline(self, name: str, pipeline_data: Dict) -> bool:
        \"\"\"Thêm pipeline\"\"\"
        if name in self._pipelines:
            return False
        
        self._pipelines[name] = pipeline_data
        self.logger.info(f"Pipeline added: {name}")
        return True
    
    def get_pipelines(self) -> Dict:
        \"\"\"Lấy danh sách pipelines\"\"\"
        return self._pipelines
    
    def get_status(self) -> Dict[str, Any]:
        \"\"\"Lấy trạng thái\"\"\"
        return {
            'running': self._running,
            'pipelines_count': len(self._pipelines),
            'initialized': self._initialized
        }
