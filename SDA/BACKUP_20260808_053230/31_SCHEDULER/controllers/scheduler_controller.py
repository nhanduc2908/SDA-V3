\"\"\"
SCHEDULER CONTROLLER - Dieu khien lap lich
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class SchedulerController:
    \"\"\"Controller cho scheduler\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.manager = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            from ..scheduler.services.scheduler_manager import SchedulerManager
            self.manager = SchedulerManager()
            self.manager.initialize()
            self._initialized = True
            self.logger.info("SchedulerController initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize SchedulerController: {e}")
            return False
    
    def list_jobs(self, group: str = None, priority: str = None) -> List[Dict]:
        \"\"\"Danh sách jobs\"\"\"
        if group:
            return self.manager.get_jobs_by_group(group)
        elif priority:
            return self.manager.get_jobs_by_priority(priority)
        else:
            return self.manager.get_all_jobs()
    
    def create_job(self, data: Dict) -> Dict:
        \"\"\"Tạo job mới\"\"\"
        return self.manager.create_job(data)
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        \"\"\"Lấy job\"\"\"
        return self.manager.get_job(job_id)
    
    def update_job(self, job_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật job\"\"\"
        return self.manager.update_job(job_id, data)
    
    def delete_job(self, job_id: str) -> bool:
        \"\"\"Xóa job\"\"\"
        return self.manager.delete_job(job_id)
    
    def run_job(self, job_id: str, params: Dict = None) -> Dict:
        \"\"\"Chạy job ngay\"\"\"
        return self.manager.run_now(job_id, params)
    
    def pause_job(self, job_id: str) -> bool:
        \"\"\"Tạm dừng job\"\"\"
        return self.manager.pause_job(job_id)
    
    def resume_job(self, job_id: str) -> bool:
        \"\"\"Tiếp tục job\"\"\"
        return self.manager.resume_job(job_id)
    
    def get_instances(self, job_id: str = None) -> List[Dict]:
        \"\"\"Lấy instances\"\"\"
        return self.manager.get_instances(job_id)
    
    def get_instance(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Lấy instance\"\"\"
        return self.manager.get_instance(instance_id)
    
    def get_execution(self, execution_id: str) -> Optional[Dict]:
        \"\"\"Lấy execution\"\"\"
        return self.manager.get_execution(execution_id)
    
    def get_history(self, job_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử\"\"\"
        return self.manager.get_history(job_id)
    
    def search_jobs(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm jobs\"\"\"
        return self.manager.search_jobs(query)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return self.manager.get_statistics()
    
    def get_dashboard(self) -> Dict:
        \"\"\"Lấy dashboard\"\"\"
        return self.manager.get_job_dashboard()
    
    def get_next_run(self, job_id: str) -> Optional[str]:
        \"\"\"Lấy thời gian chạy tiếp theo\"\"\"
        next_run = self.manager.get_next_run_time(job_id)
        return next_run.isoformat() if next_run else None
    
    def get_job_types(self) -> List[str]:
        \"\"\"Lấy danh sách loại job\"\"\"
        return ['python', 'shell', 'http', 'sql', 'report', 'export', 'email', 'custom']
    
    def get_schedule_types(self) -> List[str]:
        \"\"\"Lấy danh sách loại schedule\"\"\"
        return ['cron', 'interval', 'once']
    
    def get_priorities(self) -> List[str]:
        \"\"\"Lấy danh sách priority\"\"\"
        return ['low', 'normal', 'high', 'critical']
    
    def get_groups(self) -> List[str]:
        \"\"\"Lấy danh sách groups\"\"\"
        jobs = self.manager.get_all_jobs()
        groups = list(set(j.get('group', 'default') for j in jobs))
        return groups
