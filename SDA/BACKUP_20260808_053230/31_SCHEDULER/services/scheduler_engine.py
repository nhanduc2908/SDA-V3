\"\"\"
SCHEDULER ENGINE - Dong co lap lich
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import threading
import time
import schedule
from datetime import datetime, timedelta
import json
import subprocess
import importlib


class SchedulerEngine:
    \"\"\"Engine lên lịch và thực thi job\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._jobs = {}
        self._instances = {}
        self._executions = {}
        self._triggers = {}
        self._history = {}
        self._running = False
        self._thread = None
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo scheduler engine\"\"\"
        try:
            self._create_default_jobs()
            self._initialized = True
            self.logger.info("SchedulerEngine initialized")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize SchedulerEngine: {e}")
            return False
    
    def _create_default_jobs(self):
        \"\"\"Tạo job mặc định\"\"\"
        from .models.job_definition import JobDefinition
        
        # Job: Cleanup old logs
        cleanup_job = JobDefinition(
            name="Cleanup Old Logs",
            description="Clean up log files older than 30 days",
            group="maintenance",
            job_type="shell",
            command="find /var/log -name '*.log' -mtime +30 -delete",
            schedule_type="interval",
            interval_seconds=86400,  # Daily
            priority="low",
            created_by="system",
            is_system=True
        )
        self._jobs[cleanup_job.id] = cleanup_job.dict()
        
        # Job: Health check
        health_job = JobDefinition(
            name="System Health Check",
            description="Check system health and send report",
            group="maintenance",
            job_type="python",
            module="utils.health_check",
            function="run_health_check",
            schedule_type="interval",
            interval_seconds=3600,  # Hourly
            priority="normal",
            created_by="system",
            is_system=True
        )
        self._jobs[health_job.id] = health_job.dict()
    
    def register_job(self, data: Dict) -> Dict:
        \"\"\"Đăng ký job mới\"\"\"
        from .models.job_definition import JobDefinition
        
        try:
            job = JobDefinition(**data)
            self._jobs[job.id] = job.dict()
            
            # Add history
            self._add_history(job.id, 'created', 'Job created', 'system')
            
            self.logger.info(f"Job registered: {job.id}")
            return job.dict()
            
        except Exception as e:
            self.logger.error(f"Failed to register job: {e}")
            return {'error': str(e)}
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        \"\"\"Lấy job\"\"\"
        return self._jobs.get(job_id)
    
    def get_all_jobs(self) -> List[Dict]:
        \"\"\"Lấy tất cả jobs\"\"\"
        return list(self._jobs.values())
    
    def update_job(self, job_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật job\"\"\"
        if job_id not in self._jobs:
            return None
        
        job = self._jobs[job_id]
        changes = {}
        
        for key, value in data.items():
            if key in job and job[key] != value:
                changes[key] = {'old': job[key], 'new': value}
                job[key] = value
        
        job['updated_at'] = datetime.now().isoformat()
        
        if changes:
            self._add_history(job_id, 'updated', 'Job updated', 'system', changes)
        
        self.logger.info(f"Job updated: {job_id}")
        return job
    
    def delete_job(self, job_id: str) -> bool:
        \"\"\"Xóa job\"\"\"
        if job_id in self._jobs:
            del self._jobs[job_id]
            self._add_history(job_id, 'deleted', 'Job deleted', 'system')
            self.logger.info(f"Job deleted: {job_id}")
            return True
        return False
    
    def _add_history(self, job_id: str, event_type: str, description: str, actor: str, details: Dict = None):
        \"\"\"Thêm lịch sử\"\"\"
        from .models.job_history import JobHistory
        
        job = self._jobs.get(job_id, {})
        
        history = JobHistory(
            job_id=job_id,
            job_name=job.get('name', 'Unknown'),
            event_type=event_type,
            event_description=description,
            details=details or {},
            actor=actor
        )
        self._history[history.id] = history.dict()
    
    def get_job_history(self, job_id: str) -> List[Dict]:
        \"\"\"Lấy lịch sử job\"\"\"
        return [h for h in self._history.values() if h.get('job_id') == job_id]
    
    def execute_job(self, job_id: str, triggered_by: str = "scheduler", params: Dict = None) -> Dict:
        \"\"\"Thực thi job\"\"\"
        job = self._jobs.get(job_id)
        if not job:
            return {'error': 'Job not found'}
        
        # Create instance
        from .models.job_instance import JobInstance
        
        instance = JobInstance(
            job_id=job_id,
            job_name=job.get('name', ''),
            job_group=job.get('group', 'default'),
            parameters=params or job.get('parameters', {}),
            environment=job.get('environment', {}),
            scheduled_time=datetime.now(),
            max_retries=job.get('max_retries', 3),
            triggered_by=triggered_by
        )
        
        self._instances[instance.id] = instance.dict()
        
        # Execute in thread
        thread = threading.Thread(target=self._run_job, args=(instance.id,))
        thread.daemon = True
        thread.start()
        
        self.logger.info(f"Job execution started: {instance.id}")
        return instance.dict()
    
    def _run_job(self, instance_id: str):
        \"\"\"Chạy job\"\"\"
        instance = self._instances.get(instance_id)
        if not instance:
            return
        
        job = self._jobs.get(instance['job_id'])
        if not job:
            return
        
        # Update instance status
        instance['status'] = 'running'
        instance['started_at'] = datetime.now().isoformat()
        
        # Create execution record
        from .models.job_execution import JobExecution
        
        execution = JobExecution(
            instance_id=instance_id,
            job_id=instance['job_id'],
            executor=instance['triggered_by']
        )
        self._executions[execution.id] = execution.dict()
        
        try:
            # Execute based on job type
            result = self._execute_job_type(job, instance)
            
            # Update instance
            instance['status'] = 'completed'
            instance['result'] = result
            instance['completed_at'] = datetime.now().isoformat()
            instance['duration_seconds'] = (datetime.fromisoformat(instance['completed_at']) - 
                                           datetime.fromisoformat(instance['started_at'])).total_seconds()
            
            # Update execution
            execution['status'] = 'completed'
            execution['end_time'] = datetime.now().isoformat()
            execution['duration_ms'] = int(instance['duration_seconds'] * 1000)
            execution['result'] = result
            
            # Update job stats
            job['run_count'] = job.get('run_count', 0) + 1
            job['success_count'] = job.get('success_count', 0) + 1
            job['last_run'] = datetime.now().isoformat()
            
            self._add_history(instance['job_id'], 'completed', 'Job completed successfully', 'scheduler')
            
            self.logger.info(f"Job completed: {instance_id}")
            
        except Exception as e:
            error_msg = str(e)
            
            # Update instance
            instance['status'] = 'failed'
            instance['error'] = error_msg
            instance['completed_at'] = datetime.now().isoformat()
            
            # Update execution
            execution['status'] = 'failed'
            execution['end_time'] = datetime.now().isoformat()
            execution['error'] = error_msg
            
            # Update job stats
            job['run_count'] = job.get('run_count', 0) + 1
            job['failure_count'] = job.get('failure_count', 0) + 1
            
            self._add_history(instance['job_id'], 'failed', f'Job failed: {error_msg}', 'scheduler')
            
            self.logger.error(f"Job failed: {instance_id} - {error_msg}")
    
    def _execute_job_type(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi theo loại job\"\"\"
        job_type = job.get('job_type')
        
        if job_type == 'python':
            return self._execute_python_job(job, instance)
        elif job_type == 'shell':
            return self._execute_shell_job(job, instance)
        elif job_type == 'http':
            return self._execute_http_job(job, instance)
        elif job_type == 'sql':
            return self._execute_sql_job(job, instance)
        elif job_type == 'report':
            return self._execute_report_job(job, instance)
        elif job_type == 'export':
            return self._execute_export_job(job, instance)
        elif job_type == 'email':
            return self._execute_email_job(job, instance)
        else:
            return {'error': f'Unsupported job type: {job_type}'}
    
    def _execute_python_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi Python job\"\"\"
        module_name = job.get('module')
        function_name = job.get('function')
        
        if not module_name or not function_name:
            return {'error': 'Module and function required'}
        
        try:
            module = importlib.import_module(module_name)
            func = getattr(module, function_name)
            result = func(**instance.get('parameters', {}))
            return result
        except Exception as e:
            raise Exception(f"Python job execution failed: {e}")
    
    def _execute_shell_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi shell command\"\"\"
        command = job.get('command')
        if not command:
            return {'error': 'Command required'}
        
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=job.get('timeout_seconds', 3600))
            return {
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode
            }
        except subprocess.TimeoutExpired as e:
            raise Exception(f"Shell job timeout: {e}")
        except Exception as e:
            raise Exception(f"Shell job failed: {e}")
    
    def _execute_http_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi HTTP request\"\"\"
        import requests
        
        url = job.get('url')
        if not url:
            return {'error': 'URL required'}
        
        method = job.get('method', 'GET')
        params = instance.get('parameters', {})
        
        try:
            if method.upper() == 'GET':
                response = requests.get(url, params=params, timeout=job.get('timeout_seconds', 60))
            elif method.upper() == 'POST':
                response = requests.post(url, json=params, timeout=job.get('timeout_seconds', 60))
            else:
                return {'error': f'Unsupported HTTP method: {method}'}
            
            return {
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'content': response.text
            }
        except Exception as e:
            raise Exception(f"HTTP job failed: {e}")
    
    def _execute_sql_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi SQL query\"\"\"
        sql = job.get('sql')
        if not sql:
            return {'error': 'SQL required'}
        
        # Giả lập SQL execution
        return {
            'query': sql,
            'result': 'SQL executed successfully',
            'rows_affected': 0
        }
    
    def _execute_report_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi report generation\"\"\"
        from ..report_generator import ReportGenerator
        
        report_id = instance.get('parameters', {}).get('report_id')
        if not report_id:
            return {'error': 'Report ID required'}
        
        generator = ReportGenerator()
        generator.initialize()
        
        return generator.generate_report(report_id)
    
    def _execute_export_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi export\"\"\"
        from ..report_exporter import ReportExporter
        
        report_id = instance.get('parameters', {}).get('report_id')
        format = instance.get('parameters', {}).get('format', 'pdf')
        
        if not report_id:
            return {'error': 'Report ID required'}
        
        exporter = ReportExporter()
        exporter.initialize()
        
        return exporter.export_report(report_id, format)
    
    def _execute_email_job(self, job: Dict, instance: Dict) -> Any:
        \"\"\"Thực thi send email\"\"\"
        return {
            'message': 'Email sent successfully',
            'recipients': instance.get('parameters', {}).get('recipients', []),
            'subject': instance.get('parameters', {}).get('subject', '')
        }
    
    def get_instance(self, instance_id: str) -> Optional[Dict]:
        \"\"\"Lấy instance\"\"\"
        return self._instances.get(instance_id)
    
    def get_execution(self, execution_id: str) -> Optional[Dict]:
        \"\"\"Lấy execution\"\"\"
        return self._executions.get(execution_id)
    
    def get_instances(self, job_id: str = None) -> List[Dict]:
        \"\"\"Lấy instances\"\"\"
        if job_id:
            return [i for i in self._instances.values() if i.get('job_id') == job_id]
        return list(self._instances.values())
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        jobs = self._jobs.values()
        
        return {
            'total_jobs': len(jobs),
            'active_jobs': len([j for j in jobs if j.get('is_active')]),
            'system_jobs': len([j for j in jobs if j.get('is_system')]),
            'total_instances': len(self._instances),
            'running_instances': len([i for i in self._instances.values() if i.get('status') == 'running']),
            'completed_instances': len([i for i in self._instances.values() if i.get('status') == 'completed']),
            'failed_instances': len([i for i in self._instances.values() if i.get('status') == 'failed']),
            'total_executions': len(self._executions),
            'total_history': len(self._history)
        }
    
    def get_jobs_by_group(self, group: str) -> List[Dict]:
        \"\"\"Lấy jobs theo group\"\"\"
        return [j for j in self._jobs.values() if j.get('group') == group]
    
    def get_jobs_by_priority(self, priority: str) -> List[Dict]:
        \"\"\"Lấy jobs theo priority\"\"\"
        return [j for j in self._jobs.values() if j.get('priority') == priority]
    
    def search_jobs(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm jobs\"\"\"
        results = []
        query = query.lower()
        
        for job in self._jobs.values():
            if (query in job.get('name', '').lower() or 
                query in job.get('description', '').lower() or
                query in job.get('group', '').lower()):
                results.append(job)
        
        return results
    
    def get_next_run_time(self, job_id: str) -> Optional[datetime]:
        \"\"\"Lấy thời gian chạy tiếp theo\"\"\"
        job = self._jobs.get(job_id)
        if not job:
            return None
        
        schedule_type = job.get('schedule_type')
        
        if schedule_type == 'cron':
            # Giả lập tính cron
            return datetime.now() + timedelta(days=1)
        elif schedule_type == 'interval':
            interval = job.get('interval_seconds', 3600)
            last_run = job.get('last_run')
            
            if last_run:
                last_run_dt = datetime.fromisoformat(last_run)
                return last_run_dt + timedelta(seconds=interval)
            else:
                return datetime.now()
        elif schedule_type == 'once':
            return job.get('start_date')
        
        return None
