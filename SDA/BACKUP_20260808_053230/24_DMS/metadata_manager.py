\"\"\"
METADATA MANAGER - Quan ly metadata
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class MetadataManager:
    \"\"\"Quản lý metadata\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._metadata_schemas = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_schemas()
        self._initialized = True
        self.logger.info("MetadataManager initialized")
        return True
    
    def _load_default_schemas(self):
        \"\"\"Tải schema mặc định\"\"\"
        self._metadata_schemas = {
            'document': {
                'fields': [
                    {'name': 'author', 'type': 'string', 'required': True},
                    {'name': 'department', 'type': 'string', 'required': False},
                    {'name': 'project', 'type': 'string', 'required': False},
                    {'name': 'priority', 'type': 'string', 'required': False},
                    {'name': 'due_date', 'type': 'date', 'required': False}
                ]
            },
            'report': {
                'fields': [
                    {'name': 'report_type', 'type': 'string', 'required': True},
                    {'name': 'period', 'type': 'string', 'required': True},
                    {'name': 'department', 'type': 'string', 'required': True},
                    {'name': 'approved_by', 'type': 'string', 'required': False}
                ]
            }
        }
    
    def validate_metadata(self, doc_type: str, metadata: Dict) -> Dict:
        \"\"\"Xác thực metadata\"\"\"
        schema = self._metadata_schemas.get(doc_type)
        if not schema:
            return {'valid': True}
        
        errors = []
        fields = schema.get('fields', [])
        
        for field in fields:
            field_name = field.get('name')
            if field.get('required', False) and field_name not in metadata:
                errors.append(f"Field '{field_name}' is required")
        
        return {'valid': len(errors) == 0, 'errors': errors}
    
    def add_schema(self, name: str, schema: Dict) -> bool:
        \"\"\"Thêm schema\"\"\"
        if name in self._metadata_schemas:
            return False
        
        self._metadata_schemas[name] = schema
        self.logger.info(f"Schema added: {name}")
        return True
    
    def get_schema(self, name: str) -> Optional[Dict]:
        \"\"\"Lấy schema\"\"\"
        return self._metadata_schemas.get(name)
    
    def get_all_schemas(self) -> Dict:
        \"\"\"Lấy tất cả schemas\"\"\"
        return self._metadata_schemas
