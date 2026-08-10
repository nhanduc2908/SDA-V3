\"\"\"
CI/CD MANAGER - Quan ly CI/CD
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import subprocess
import os
from datetime import datetime


class CICDManager:
    \"\"\"Quản lý CI/CD\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._jobs = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("CICDManager initialized")
        return True
    
    def run_job(self, job_name: str, script: str, env: Dict = None) -> Dict:
        \"\"\"Chạy job\"\"\"
        job_id = f"{job_name}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        self.logger.info(f"Running job: {job_id}")
        
        try:
            # Tạo environment
            env_vars = os.environ.copy()
            if env:
                env_vars.update(env)
            
            # Chạy script
            result = subprocess.run(
                script,
                shell=True,
                capture_output=True,
                text=True,
                env=env_vars
            )
            
            status = 'success' if result.returncode == 0 else 'failed'
            
            job_result = {
                'id': job_id,
                'name': job_name,
                'status': status,
                'output': result.stdout,
                'error': result.stderr,
                'return_code': result.returncode,
                'started_at': datetime.now().isoformat(),
                'completed_at': datetime.now().isoformat()
            }
            
            self._jobs[job_id] = job_result
            self.logger.info(f"Job completed: {job_id} -> {status}")
            return job_result
            
        except Exception as e:
            self.logger.error(f"Job failed: {e}")
            return {
                'id': job_id,
                'name': job_name,
                'status': 'failed',
                'error': str(e),
                'started_at': datetime.now().isoformat(),
                'completed_at': datetime.now().isoformat()
            }
    
    def run_pipeline(self, pipeline_id: str) -> Dict:
        \"\"\"Chạy pipeline\"\"\"
        from .pipeline_manager import PipelineManager
        pipeline_manager = PipelineManager()
        pipeline = pipeline_manager.get_pipeline(pipeline_id)
        
        if not pipeline:
            return {'error': 'Pipeline not found'}
        
        stages = pipeline.get('stages', [])
        results = []
        
        for stage in stages:
            stage_name = stage.get('name')
            script = stage.get('script')
            
            if not script:
                continue
            
            result = self.run_job(stage_name, script)
            results.append(result)
            
            if result['status'] == 'failed':
                break
        
        return {
            'pipeline_id': pipeline_id,
            'stages': results,
            'overall_status': 'success' if all(r['status'] == 'success' for r in results) else 'failed'
        }
    
    def get_jobs(self, status: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách jobs\"\"\"
        jobs = list(self._jobs.values())
        if status:
            jobs = [j for j in jobs if j['status'] == status]
        return jobs
    
    def get_job(self, job_id: str) -> Optional[Dict]:
        \"\"\"Lấy job\"\"\"
        return self._jobs.get(job_id)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._jobs)
        success = len([j for j in self._jobs.values() if j['status'] == 'success'])
        failed = len([j for j in self._jobs.values() if j['status'] == 'failed'])
        
        return {
            'total_jobs': total,
            'success': success,
            'failed': failed,
            'success_rate': (success / total * 100) if total > 0 else 0
        }
