\"\"\"
EXIM MANAGER - Quản lý xuất nhập
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import os
import json


class EximManager:
    \"\"\"Quản lý EXIM\"\"\"
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = False
        self._jobs = {}
        self._logs = {}
        self.logger = logging.getLogger(__name__)
        self._config = {}
        
        # Load configuration
        self._load_config()
    
    def _load_config(self):
        \"\"\"Load configuration\"\"\"
        self._config = {
            'upload_dir': 'uploads/',
            'download_dir': 'downloads/',
            'log_dir': 'logs/',
            'max_file_size': 100 * 1024 * 1024,  # 100MB
            'allowed_formats': ['csv', 'excel', 'json', 'xml', 'pdf', 'html'],
            'default_export_format': 'csv',
            'default_import_format': 'csv',
            'charset': 'utf-8',
            'timeout': 3600,
            'retry_count': 3,
            'batch_size': 1000
        }
        
        # Create directories
        for dir_name in ['uploads/', 'downloads/', 'logs/']:
            os.makedirs(dir_name, exist_ok=True)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            # Load existing jobs
            self._load_jobs()
            self._initialized = True
            self.logger.info(\"EximManager initialized successfully\")
            return True
        except Exception as e:
            self.logger.error(f\"Failed to initialize EximManager: {e}\")
            return False
    
    def _load_jobs(self):
        \"\"\"Load jobs from storage\"\"\"
        try:
            if os.path.exists('exim_jobs.json'):
                with open('exim_jobs.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._jobs = data.get('jobs', {})
        except Exception as e:
            self.logger.warning(f\"Could not load jobs: {e}\")
    
    def _save_jobs(self):
        \"\"\"Save jobs to storage\"\"\"
        try:
            with open('exim_jobs.json', 'w', encoding='utf-8') as f:
                json.dump({'jobs': self._jobs}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f\"Failed to save jobs: {e}\")
    
    def create_job(self, data: Dict) -> Dict:
        \"\"\"Tạo công việc mới\"\"\"
        from .models.exim_job import EximJob
        
        try:
            job = EximJob(**data)
            self._jobs[job.id] = job.dict()
            self._save_jobs()
            
            self.logger.info(f\"Job created: {job.id} - {job.name}\")
            return job.dict()
            
        except Exception as e:
            self.logger.error(f\"Failed to create job: {e}\")
            return {'error': str(e)}
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        \"\"\"Lấy job\"\"\"
        return self._jobs.get(job_id)
    
    def get_all_jobs(self, status: str = None, type: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả jobs\"\"\"
        jobs = list(self._jobs.values())
        
        if status:
            jobs = [j for j in jobs if j.get('status') == status]
        
        if type:
            jobs = [j for j in jobs if j.get('type') == type]
        
        return jobs
    
    def update_job(self, job_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật job\"\"\"
        if job_id not in self._jobs:
            return None
        
        job = self._jobs[job_id]
        
        # Update fields
        for key, value in data.items():
            if key in job:
                job[key] = value
        
        job['updated_at'] = datetime.now().isoformat()
        job['version'] = job.get('version', 0) + 1
        
        self._save_jobs()
        self.logger.info(f\"Job updated: {job_id}\")
        return job
    
    def delete_job(self, job_id: str) -> bool:
        \"\"\"Xóa job\"\"\"
        if job_id in self._jobs:
            del self._jobs[job_id]
            self._save_jobs()
            self.logger.info(f\"Job deleted: {job_id}\")
            return True
        return False
    
    def execute_job(self, job_id: str) -> Dict:
        \"\"\"Thực thi job\"\"\"
        job = self.get_job(job_id)
        if not job:
            return {'error': 'Job not found'}
        
        # Update status
        job['status'] = 'running'
        job['started_at'] = datetime.now().isoformat()
        job['execution_count'] = job.get('execution_count', 0) + 1
        self._save_jobs()
        
        try:
            if job['type'] == 'export':
                result = self._execute_export(job)
            else:
                result = self._execute_import(job)
            
            # Update success
            job['status'] = 'completed'
            job['completed_at'] = datetime.now().isoformat()
            job['last_execution'] = datetime.now().isoformat()
            job['success_count'] = job.get('success_count', 0) + 1
            
            self._save_jobs()
            self.logger.info(f\"Job completed: {job_id}\")
            
            return {'success': True, 'result': result}
            
        except Exception as e:
            job['status'] = 'failed'
            job['error_message'] = str(e)
            job['failure_count'] = job.get('failure_count', 0) + 1
            
            self._save_jobs()
            self.logger.error(f\"Job failed: {job_id} - {e}\")
            
            return {'error': str(e)}
    
    def _execute_export(self, job: Dict) -> Dict:
        \"\"\"Thực thi export\"\"\"
        from .exim_exporter import EximExporter
        
        exporter = EximExporter()
        exporter.initialize()
        
        # Fetch data
        data = self._fetch_data(job)
        
        # Export
        format_type = job.get('target_type', 'csv')
        result = exporter.export(data, format_type, job.get('target_config', {}))
        
        return {
            'records': len(data),
            'format': format_type,
            'filename': result.get('filename'),
            'size': len(result.get('data', ''))
        }
    
    def _execute_import(self, job: Dict) -> Dict:
        \"\"\"Thực thi import\"\"\"
        from .exim_importer import EximImporter
        from .exim_validator import EximValidator
        
        importer = EximImporter()
        validator = EximValidator()
        
        importer.initialize()
        validator.initialize()
        
        # Read data
        data = self._read_import_file(job)
        
        # Validate
        if job.get('validation_rules'):
            validation_result = validator.validate(data, job.get('validation_rules', []))
            data = validation_result.get('valid_data', [])
        
        # Import
        result = importer.import_data(data, job)
        
        return {
            'total_records': len(data),
            'success_records': result.get('success_records', 0),
            'error_records': result.get('error_records', 0),
            'skipped_records': result.get('skipped_records', 0)
        }
    
    def _fetch_data(self, job: Dict) -> List[Dict]:
        \"\"\"Lấy dữ liệu\"\"\"
        # Giả lập lấy dữ liệu
        return [
            {'id': i, 'name': f'Record {i}', 'value': i * 100}
            for i in range(1, 101)
        ]
    
    def _read_import_file(self, job: Dict) -> List[Dict]:
        \"\"\"Đọc file import\"\"\"
        # Giả lập đọc file
        return [
            {'id': 1, 'name': 'Item 1', 'value': 100},
            {'id': 2, 'name': 'Item 2', 'value': 200}
        ]
    
    def pause_job(self, job_id: str) -> bool:
        \"\"\"Tạm dừng job\"\"\"
        job = self.get_job(job_id)
        if job and job.get('status') == 'running':
            job['status'] = 'paused'
            self._save_jobs()
            return True
        return False
    
    def resume_job(self, job_id: str) -> bool:
        \"\"\"Tiếp tục job\"\"\"
        job = self.get_job(job_id)
        if job and job.get('status') == 'paused':
            job['status'] = 'running'
            self._save_jobs()
            return True
        return False
    
    def cancel_job(self, job_id: str) -> bool:
        \"\"\"Hủy job\"\"\"
        job = self.get_job(job_id)
        if job and job.get('status') in ['pending', 'running', 'paused']:
            job['status'] = 'cancelled'
            job['completed_at'] = datetime.now().isoformat()
            self._save_jobs()
            return True
        return False
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        jobs = self._jobs.values()
        
        return {
            'total_jobs': len(jobs),
            'export_jobs': len([j for j in jobs if j.get('type') == 'export']),
            'import_jobs': len([j for j in jobs if j.get('type') == 'import']),
            'pending_jobs': len([j for j in jobs if j.get('status') == 'pending']),
            'running_jobs': len([j for j in jobs if j.get('status') == 'running']),
            'completed_jobs': len([j for j in jobs if j.get('status') == 'completed']),
            'failed_jobs': len([j for j in jobs if j.get('status') == 'failed']),
            'total_records_processed': sum(j.get('processed_records', 0) for j in jobs),
            'total_success_records': sum(j.get('success_records', 0) for j in jobs)
        }
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'jobs_count': len(self._jobs),
            'timestamp': datetime.now().isoformat()
        }
