\"\"\"
MODEL MANAGER - Quan ly model
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json
from datetime import datetime


class ModelManager:
    \"\"\"Quản lý model\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._models = {}
        self._versions = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_models()
        self._initialized = True
        self.logger.info("ModelManager initialized")
        return True
    
    def _load_default_models(self):
        \"\"\"Tải models mặc định\"\"\"
        self._models = {
            'document_classifier_v1': {
                'name': 'document_classifier',
                'version': '1.0.0',
                'type': 'classification',
                'algorithm': 'random_forest',
                'status': 'ready',
                'accuracy': 0.92,
                'created_at': datetime.now().isoformat()
            },
            'sentiment_analyzer_v1': {
                'name': 'sentiment_analyzer',
                'version': '1.0.0',
                'type': 'sentiment',
                'algorithm': 'lstm',
                'status': 'ready',
                'accuracy': 0.88,
                'created_at': datetime.now().isoformat()
            }
        }
    
    def get_model(self, model_name: str) -> Optional[Dict]:
        \"\"\"Lấy model\"\"\"
        return self._models.get(model_name)
    
    def get_models(self, model_type: str = None) -> Dict:
        \"\"\"Lấy danh sách models\"\"\"
        if model_type:
            return {k: v for k, v in self._models.items() if v.get('type') == model_type}
        return self._models
    
    def get_versions(self, model_name: str) -> List[Dict]:
        \"\"\"Lấy versions\"\"\"
        versions = []
        for model_id, model in self._models.items():
            if model.get('name') == model_name:
                versions.append(model)
        return versions
    
    def register_model(self, model_data: Dict) -> bool:
        \"\"\"Đăng ký model\"\"\"
        model_id = f"{model_data['name']}_v{model_data['version']}"
        if model_id in self._models:
            return False
        
        model_data['created_at'] = datetime.now().isoformat()
        self._models[model_id] = model_data
        self.logger.info(f"Model registered: {model_id}")
        return True
    
    def update_model(self, model_id: str, data: Dict) -> bool:
        \"\"\"Cập nhật model\"\"\"
        if model_id not in self._models:
            return False
        
        self._models[model_id].update(data)
        self.logger.info(f"Model updated: {model_id}")
        return True
    
    def delete_model(self, model_id: str) -> bool:
        \"\"\"Xóa model\"\"\"
        if model_id in self._models:
            del self._models[model_id]
            self.logger.info(f"Model deleted: {model_id}")
            return True
        return False
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        model_types = {}
        for model in self._models.values():
            model_type = model.get('type', 'unknown')
            model_types[model_type] = model_types.get(model_type, 0) + 1
        
        return {
            'total_models': len(self._models),
            'by_type': model_types,
            'ready_models': len([m for m in self._models.values() if m.get('status') == 'ready'])
        }
