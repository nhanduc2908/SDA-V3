\"\"\"
SCHEDULER MANAGER - Quan ly lap lich
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class SchedulerManager:
    \"\"\"Quản lý scheduler\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.engine = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from .scheduler_engine import SchedulerEngine
            self.engine = SchedulerEngine()
            self.engine.initialize()
            
            self._initialized = True
            self.logger.info("SchedulerManager initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize SchedulerManager: {e}")
            return False
    
    def create_job(self, data: Dict) -> Dict:
        \"\"\"Tạo job mới\"\"\"
        return self.engine.register_job(data)
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        \"\"\"Lấy job\"\"\"
        return self.engine.get_job(job_id)
    
    def get_all_jobs(self) -> List[Dict]:
        \"\"\"Lấy tất cả jobs\"\"\"
        return self.engine.get_all_jobs()
    
    def update_job(self, job_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật job\"\"\"
        return self.engine.update_job(job_id, data)
    
    def delete_job(self, job_id: str) -> bool:
        \"\"\"Xóa job\"\"\"
        return self.engine.delete_job(job_id)
    
    def execute_job(self, job_id: str, triggered_by: str = "user", params: Dict = None) -> Dict:
        \"\"\"Thực thi job ngay\"\"\"
        return self.engine.execute_job(job_id, triggered_by, params)
    
    def get_instance(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Lấy instance\"\"\"
        return self.engine.get_instance(instance_id)
    
    def get_instances(self, job_id: str = None) -> List[Dict]:
        \"\"\"Lấy instances\"\"\"
        return self.engine.get_instances(job_id)
    
    def get_execution(self, execution_id: str) -> Optional[Dict]:
        \"\"\"Lấy execution\"\"\"
        return self.engine.get_execution(execution_id)
    
    def get_history(self, job_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử\"\"\"
        return self.engine.get_job_history(job_id)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return self.engine.get_statistics()
    
    def get_jobs_by_group(self, group: str) -> List[Dict]:
        \"\"\"Lấy jobs theo group\"\"\"
        return self.engine.get_jobs_by_group(group)
    
    def get_jobs_by_priority(self, priority: str) -> List[Dict]:
        \"\"\"Lấy jobs theo priority\"\"\"
        return self.engine.get_jobs_by_priority(priority)
    
    def search_jobs(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm jobs\"\"\"
        return self.engine.search_jobs(query)
    
    def get_next_run_time(self, job_id: str) -> Optional[datetime]:
        \"\"\"Lấy thời gian chạy tiếp theo\"\"\"
        return self.engine.get_next_run_time(job_id)
    
    def pause_job(self, job_id: str) -> bool:
        \"\"\"Tạm dừng job\"\"\"
        job = self.get_job(job_id)
        if not job:
            return False
        
        return self.update_job(job_id, {'is_active': False}) is not None
    
    def resume_job(self, job_id: str) -> bool:
        \"\"\"Tiếp tục job\"\"\"
        job = self.get_job(job_id)
        if not job:
            return False
        
        return self.update_job(job_id, {'is_active': True}) is not None
    
    def run_now(self, job_id: str, params: Dict = None) -> Dict:
        \"\"\"Chạy job ngay lập tức\"\"\"
        return self.execute_job(job_id, "manual", params)
    
    def get_job_dashboard(self) -> Dict:
        \"\"\"Lấy dashboard\"\"\"
        stats = self.get_statistics()
        jobs = self.get_all_jobs()
        
        return {
            'statistics': stats,
            'jobs': jobs,
            'recent_executions': self.engine.get_instances()[:10]
        }
