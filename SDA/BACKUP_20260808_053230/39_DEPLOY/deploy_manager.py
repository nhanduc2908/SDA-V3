\"\"\"
DEPLOY MANAGER - Quan ly Deploy chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class DeployManager(metaclass=Singleton):
    \"\"\"Quản lý Deploy tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._deployments = {}
        self._pipelines = {}
        self._environments = {}
        self._artifacts = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Deploy Manager\"\"\"
        try:
            from .ci_cd_manager import CICDManager
            from .pipeline_manager import PipelineManager
            from .build_manager import BuildManager
            from .deployment_manager import DeploymentManager
            
            self.ci_cd_manager = CICDManager()
            self.pipeline_manager = PipelineManager()
            self.build_manager = BuildManager()
            self.deployment_manager = DeploymentManager()
            
            self.ci_cd_manager.initialize()
            self.pipeline_manager.initialize()
            self.build_manager.initialize()
            self.deployment_manager.initialize()
            
            self._load_default_environments()
            self._load_default_pipelines()
            self._initialized = True
            self.logger.info("Deploy Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Deploy Manager: {e}")
            return False
    
    def _load_default_environments(self):
        \"\"\"Tải môi trường mặc định\"\"\"
        from .models.environment import Environment
        
        default_envs = [
            Environment(
                name="development",
                type="development",
                hosts=["localhost"],
                created_by="system"
            ),
            Environment(
                name="staging",
                type="staging",
                hosts=["staging.sda.com"],
                created_by="system"
            ),
            Environment(
                name="production",
                type="production",
                hosts=["server1.sda.com", "server2.sda.com"],
                created_by="system"
            )
        ]
        
        for env in default_envs:
            self._environments[env.id] = env
    
    def _load_default_pipelines(self):
        \"\"\"Tải pipelines mặc định\"\"\"
        from .models.pipeline import Pipeline
        
        default_pipeline = Pipeline(
            name="Deploy Pipeline",
            description="Pipeline for deploying SDA system",
            trigger="manual",
            stages=[
                {"name": "Build", "script": "build.sh", "timeout": 600},
                {"name": "Test", "script": "test.sh", "timeout": 300},
                {"name": "Deploy", "script": "deploy.sh", "timeout": 600}
            ],
            created_by="system"
        )
        
        self._pipelines[default_pipeline.id] = default_pipeline
    
    def get_deployments(self, environment: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách deployments\"\"\"
        deployments = list(self._deployments.values())
        if environment:
            deployments = [d for d in deployments if d.environment == environment]
        return [d.dict() for d in deployments]
    
    def get_pipelines(self) -> List[Dict]:
        \"\"\"Lấy danh sách pipelines\"\"\"
        return [p.dict() for p in self._pipelines.values()]
    
    def get_environments(self) -> List[Dict]:
        \"\"\"Lấy danh sách environments\"\"\"
        return [e.dict() for e in self._environments.values()]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_deployments = len(self._deployments)
        success = len([d for d in self._deployments.values() if d.status == 'success'])
        failed = len([d for d in self._deployments.values() if d.status == 'failed'])
        
        return {
            'total_deployments': total_deployments,
            'success_rate': (success / total_deployments * 100) if total_deployments > 0 else 0,
            'success': success,
            'failed': failed,
            'running': len([d for d in self._deployments.values() if d.status == 'running']),
            'total_pipelines': len(self._pipelines),
            'total_environments': len(self._environments)
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'deploy_manager': self._initialized,
            'ci_cd_manager': hasattr(self, 'ci_cd_manager'),
            'pipeline_manager': hasattr(self, 'pipeline_manager'),
            'build_manager': hasattr(self, 'build_manager'),
            'deployment_manager': hasattr(self, 'deployment_manager')
        }
