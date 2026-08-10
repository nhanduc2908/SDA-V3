\"\"\"
PIPELINE MANAGER - Quan ly Pipeline
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class PipelineManager:
    \"\"\"Quản lý pipeline\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._pipelines = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_pipelines()
        self._initialized = True
        self.logger.info("PipelineManager initialized")
        return True
    
    def _load_default_pipelines(self):
        \"\"\"Tải pipelines mặc định\"\"\"
        from .models.pipeline import Pipeline
        
        default_pipelines = [
            {
                'name': 'Build & Test',
                'description': 'Build and test the application',
                'trigger': 'push',
                'stages': [
                    {'name': 'Build', 'script': 'build.sh'},
                    {'name': 'Test', 'script': 'test.sh'}
                ]
            },
            {
                'name': 'Deploy to Staging',
                'description': 'Deploy to staging environment',
                'trigger': 'manual',
                'stages': [
                    {'name': 'Build', 'script': 'build.sh'},
                    {'name': 'Deploy', 'script': 'deploy.sh staging'}
                ]
            },
            {
                'name': 'Deploy to Production',
                'description': 'Deploy to production environment',
                'trigger': 'manual',
                'stages': [
                    {'name': 'Build', 'script': 'build.sh'},
                    {'name': 'Test', 'script': 'test.sh'},
                    {'name': 'Deploy', 'script': 'deploy.sh production'}
                ]
            }
        ]
        
        for data in default_pipelines:
            pipeline = Pipeline(
                name=data['name'],
                description=data['description'],
                trigger=data['trigger'],
                stages=data['stages'],
                created_by='system'
            )
            self._pipelines[pipeline.id] = pipeline
    
    def create_pipeline(self, data: Dict) -> Dict:
        \"\"\"Tạo pipeline\"\"\"
        from .models.pipeline import Pipeline
        
        pipeline = Pipeline(
            name=data.get('name', 'New Pipeline'),
            description=data.get('description'),
            stages=data.get('stages', []),
            trigger=data.get('trigger', 'manual'),
            trigger_config=data.get('trigger_config', {}),
            created_by=data.get('created_by', 'system'),
            notify_on_success=data.get('notify_on_success', True),
            notify_on_failure=data.get('notify_on_failure', True)
        )
        
        self._pipelines[pipeline.id] = pipeline
        self.logger.info(f"Pipeline created: {pipeline.id}")
        return pipeline.dict()
    
    def get_pipeline(self, pipeline_id: str) -> Optional[Dict]:
        \"\"\"Lấy pipeline\"\"\"
        pipeline = self._pipelines.get(pipeline_id)
        return pipeline.dict() if pipeline else None
    
    def get_all_pipelines(self) -> List[Dict]:
        \"\"\"Lấy tất cả pipelines\"\"\"
        return [p.dict() for p in self._pipelines.values()]
    
    def update_pipeline(self, pipeline_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật pipeline\"\"\"
        if pipeline_id not in self._pipelines:
            return None
        
        pipeline = self._pipelines[pipeline_id]
        for key, value in data.items():
            if hasattr(pipeline, key):
                setattr(pipeline, key, value)
        
        pipeline.updated_at = datetime.now()
        self.logger.info(f"Pipeline updated: {pipeline_id}")
        return pipeline.dict()
    
    def delete_pipeline(self, pipeline_id: str) -> bool:
        \"\"\"Xóa pipeline\"\"\"
        if pipeline_id in self._pipelines:
            del self._pipelines[pipeline_id]
            self.logger.info(f"Pipeline deleted: {pipeline_id}")
            return True
        return False
    
    def run_pipeline(self, pipeline_id: str) -> Dict:
        \"\"\"Chạy pipeline\"\"\"
        from .ci_cd_manager import CICDManager
        
        pipeline = self.get_pipeline(pipeline_id)
        if not pipeline:
            return {'error': 'Pipeline not found'}
        
        ci_cd = CICDManager()
        result = ci_cd.run_pipeline(pipeline_id)
        
        # Update pipeline status
        if pipeline_id in self._pipelines:
            self._pipelines[pipeline_id].status = result.get('overall_status', 'failed')
            self._pipelines[pipeline_id].last_run = datetime.now()
            self._pipelines[pipeline_id].last_result = result
        
        return result
