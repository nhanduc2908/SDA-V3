\"\"\"
DEPLOYMENT MANAGER - Quan ly trien khai
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
import time


class DeploymentManager:
    \"\"\"Quản lý triển khai\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._deployments = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DeploymentManager initialized")
        return True
    
    def create_deployment(self, data: Dict) -> Dict:
        \"\"\"Tạo triển khai mới\"\"\"
        from .models.deployment import Deployment
        
        deploy_id = data.get('id') or str(uuid.uuid4())[:8]
        
        deployment = Deployment(
            id=deploy_id,
            name=data.get('name', f"Deploy_{datetime.now().strftime('%Y%m%d_%H%M%S')}"),
            version=data.get('version', '1.0.0'),
            environment=data.get('environment', 'development'),
            config=data.get('config', {}),
            variables=data.get('variables', {}),
            created_by=data.get('created_by', 'system'),
            recipients=data.get('recipients', [])
        )
        
        self._deployments[deploy_id] = deployment
        self.logger.info(f"Deployment created: {deploy_id}")
        return deployment.dict()
    
    def start_deployment(self, deploy_id: str) -> Optional[Dict]:
        \"\"\"Bắt đầu triển khai\"\"\"
        if deploy_id not in self._deployments:
            return None
        
        deployment = self._deployments[deploy_id]
        deployment.status = 'running'
        deployment.started_at = datetime.now()
        
        self.logger.info(f"Deployment started: {deploy_id}")
        return deployment.dict()
    
    def complete_deployment(self, deploy_id: str, success: bool) -> Optional[Dict]:
        \"\"\"Hoàn thành triển khai\"\"\"
        if deploy_id not in self._deployments:
            return None
        
        deployment = self._deployments[deploy_id]
        deployment.status = 'success' if success else 'failed'
        deployment.completed_at = datetime.now()
        
        if deployment.started_at:
            deployment.duration = (deployment.completed_at - deployment.started_at).total_seconds()
        
        # Cập nhật version cho environment
        if success and deployment.status == 'success':
            self._update_environment_version(deployment.environment, deployment.version)
        
        self.logger.info(f"Deployment completed: {deploy_id} -> {deployment.status}")
        return deployment.dict()
    
    def _update_environment_version(self, environment: str, version: str):
        \"\"\"Cập nhật version cho environment\"\"\"
        from .environment_manager import EnvironmentManager
        env_manager = EnvironmentManager()
        env_manager.update_environment(environment, {'current_version': version})
    
    def get_deployment(self, deploy_id: str) -> Optional[Dict]:
        \"\"\"Lấy thông tin triển khai\"\"\"
        deployment = self._deployments.get(deploy_id)
        return deployment.dict() if deployment else None
    
    def get_deployments_by_environment(self, environment: str) -> List[Dict]:
        \"\"\"Lấy deployments theo environment\"\"\"
        return [d.dict() for d in self._deployments.values() if d.environment == environment]
    
    def get_latest_deployment(self, environment: str) -> Optional[Dict]:
        \"\"\"Lấy deployment mới nhất\"\"\"
        deployments = [d for d in self._deployments.values() if d.environment == environment]
        if not deployments:
            return None
        
        deployments.sort(key=lambda x: x.created_at, reverse=True)
        return deployments[0].dict()
    
    def add_log(self, deploy_id: str, message: str, level: str = "INFO") -> bool:
        \"\"\"Thêm log\"\"\"
        if deploy_id not in self._deployments:
            return False
        
        deployment = self._deployments[deploy_id]
        deployment.logs.append({
            'timestamp': datetime.now().isoformat(),
            'message': message,
            'level': level
        })
        
        return True
    
    def get_logs(self, deploy_id: str) -> List[Dict]:
        \"\"\"Lấy logs\"\"\"
        if deploy_id not in self._deployments:
            return []
        
        return self._deployments[deploy_id].logs
