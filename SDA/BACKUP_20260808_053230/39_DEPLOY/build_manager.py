\"\"\"
BUILD MANAGER - Quan ly build
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
import subprocess
import os
from datetime import datetime


class BuildManager:
    \"\"\"Quản lý build\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._builds = {}
        self._artifacts = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("BuildManager initialized")
        return True
    
    def start_build(self, data: Dict) -> Dict:
        \"\"\"Bắt đầu build\"\"\"
        build_id = str(uuid.uuid4())[:8]
        
        build = {
            'id': build_id,
            'name': data.get('name', f"Build_{datetime.now().strftime('%Y%m%d_%H%M%S')}"),
            'version': data.get('version', '1.0.0'),
            'environment': data.get('environment', 'development'),
            'status': 'running',
            'started_at': datetime.now().isoformat(),
            'completed_at': None,
            'duration': None,
            'logs': [],
            'artifacts': [],
            'created_by': data.get('created_by', 'system')
        }
        
        self._builds[build_id] = build
        self.logger.info(f"Build started: {build_id}")
        return build
    
    def complete_build(self, build_id: str, success: bool, artifacts: List = None) -> Optional[Dict]:
        \"\"\"Hoàn thành build\"\"\"
        if build_id not in self._builds:
            return None
        
        build = self._builds[build_id]
        build['status'] = 'success' if success else 'failed'
        build['completed_at'] = datetime.now().isoformat()
        
        if build['started_at']:
            start = datetime.fromisoformat(build['started_at'])
            end = datetime.fromisoformat(build['completed_at'])
            build['duration'] = (end - start).total_seconds()
        
        if artifacts:
            build['artifacts'] = artifacts
            for artifact in artifacts:
                self._artifacts[artifact['id']] = artifact
        
        self.logger.info(f"Build completed: {build_id} -> {build['status']}")
        return build
    
    def add_build_log(self, build_id: str, message: str) -> bool:
        \"\"\"Thêm log build\"\"\"
        if build_id not in self._builds:
            return False
        
        self._builds[build_id]['logs'].append({
            'timestamp': datetime.now().isoformat(),
            'message': message
        })
        
        return True
    
    def get_build(self, build_id: str) -> Optional[Dict]:
        \"\"\"Lấy build\"\"\"
        return self._builds.get(build_id)
    
    def get_builds(self, environment: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách builds\"\"\"
        builds = list(self._builds.values())
        if environment:
            builds = [b for b in builds if b['environment'] == environment]
        return builds
    
    def get_artifacts(self, build_id: str = None) -> List[Dict]:
        \"\"\"Lấy artifacts\"\"\"
        if build_id:
            if build_id in self._builds:
                return self._builds[build_id]['artifacts']
            return []
        
        return list(self._artifacts.values())
    
    def download_artifact(self, artifact_id: str) -> Optional[bytes]:
        \"\"\"Download artifact\"\"\"
        artifact = self._artifacts.get(artifact_id)
        if not artifact:
            return None
        
        # Giả lập download
        return b'Artifact content'
