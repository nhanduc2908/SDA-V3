\"\"\"
INT MANAGER - Quản lý tích hợp
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json
import os


class IntManager:
    \"\"\"Quản lý tích hợp\"\"\"
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = False
        self._integrations = {}
        self._logs = {}
        self._mappings = {}
        self.logger = logging.getLogger(__name__)
        self._config = {}
        
        self._load_config()
    
    def _load_config(self):
        \"\"\"Load configuration\"\"\"
        self._config = {
            'max_retry': 3,
            'timeout': 30,
            'batch_size': 1000,
            'log_level': 'INFO',
            'enable_audit': True
        }
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        try:
            self._load_integrations()
            self._load_mappings()
            self._load_default_integrations()
            self._initialized = True
            self.logger.info(\"IntManager initialized successfully\")
            return True
        except Exception as e:
            self.logger.error(f\"Failed to initialize IntManager: {e}\")
            return False
    
    def _load_default_integrations(self):
        \"\"\"Load default integrations\"\"\"
        default_integrations = [
            {
                'name': 'Customer Sync ERP to CRM',
                'code': 'CUST_SYNC',
                'integration_type': 'api',
                'direction': 'outbound',
                'source_system': 'ERP',
                'source_type': 'database',
                'target_system': 'CRM',
                'target_type': 'api',
                'created_by': 'system',
                'mapping': {'id': 'customer_id', 'name': 'customer_name', 'email': 'email'}
            },
            {
                'name': 'Sales Order Sync',
                'code': 'ORDER_SYNC',
                'integration_type': 'message',
                'direction': 'bidirectional',
                'source_system': 'CRM',
                'source_type': 'queue',
                'target_system': 'ERP',
                'target_type': 'api',
                'created_by': 'system',
                'mapping': {'order_id': 'order_number', 'amount': 'total_amount'}
            },
            {
                'name': 'Product Import',
                'code': 'PRODUCT_IMPORT',
                'integration_type': 'file',
                'direction': 'inbound',
                'source_system': 'EXIM',
                'source_type': 'file',
                'target_system': 'RMS',
                'target_type': 'database',
                'created_by': 'system',
                'mapping': {'code': 'product_code', 'name': 'product_name', 'price': 'price'}
            }
        ]
        
        for int_data in default_integrations:
            existing = self.get_integration_by_code(int_data['code'])
            if not existing:
                self.create_integration(int_data)
    
    def _load_integrations(self):
        \"\"\"Load integrations from storage\"\"\"
        try:
            if os.path.exists('int_integrations.json'):
                with open('int_integrations.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._integrations = data.get('integrations', {})
        except Exception as e:
            self.logger.warning(f\"Could not load integrations: {e}\")
    
    def _save_integrations(self):
        \"\"\"Save integrations to storage\"\"\"
        try:
            with open('int_integrations.json', 'w', encoding='utf-8') as f:
                json.dump({'integrations': self._integrations}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f\"Failed to save integrations: {e}\")
    
    def _load_mappings(self):
        \"\"\"Load mappings from storage\"\"\"
        try:
            if os.path.exists('int_mappings.json'):
                with open('int_mappings.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._mappings = data.get('mappings', {})
        except Exception as e:
            self.logger.warning(f\"Could not load mappings: {e}\")
    
    def _save_mappings(self):
        \"\"\"Save mappings to storage\"\"\"
        try:
            with open('int_mappings.json', 'w', encoding='utf-8') as f:
                json.dump({'mappings': self._mappings}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.logger.error(f\"Failed to save mappings: {e}\")
    
    def create_integration(self, data: Dict) -> Dict:
        \"\"\"Tạo tích hợp mới\"\"\"
        from .models.integration import Integration
        
        try:
            # Check if code exists
            existing = self.get_integration_by_code(data.get('code'))
            if existing:
                return {'error': f\"Integration code '{data.get('code')}' already exists\"}
            
            integration = Integration(**data)
            self._integrations[integration.id] = integration.dict()
            self._save_integrations()
            
            self.logger.info(f\"Integration created: {integration.id} - {integration.name}\")
            return integration.dict()
            
        except Exception as e:
            self.logger.error(f\"Failed to create integration: {e}\")
            return {'error': str(e)}
    
    def get_integration(self, integration_id: str) -> Optional[Dict]:
        \"\"\"Lấy integration\"\"\"
        return self._integrations.get(integration_id)
    
    def get_integration_by_code(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy integration theo code\"\"\"
        for integration in self._integrations.values():
            if integration.get('code') == code:
                return integration
        return None
    
    def get_all_integrations(self, integration_type: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả integrations\"\"\"
        integrations = list(self._integrations.values())
        if integration_type:
            integrations = [i for i in integrations if i.get('integration_type') == integration_type]
        return integrations
    
    def update_integration(self, integration_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật integration\"\"\"
        if integration_id not in self._integrations:
            return None
        
        integration = self._integrations[integration_id]
        for key, value in data.items():
            if key in integration:
                integration[key] = value
        
        integration['updated_at'] = datetime.now().isoformat()
        integration['version'] = integration.get('version', 0) + 1
        self._save_integrations()
        
        self.logger.info(f\"Integration updated: {integration_id}\")
        return integration
    
    def delete_integration(self, integration_id: str) -> bool:
        \"\"\"Xóa integration\"\"\"
        if integration_id in self._integrations:
            del self._integrations[integration_id]
            self._save_integrations()
            self.logger.info(f\"Integration deleted: {integration_id}\")
            return True
        return False
    
    def create_mapping(self, data: Dict) -> Dict:
        \"\"\"Tạo mapping mới\"\"\"
        from .models.data_mapping import DataMapping
        
        try:
            mapping = DataMapping(**data)
            self._mappings[mapping.id] = mapping.dict()
            self._save_mappings()
            
            self.logger.info(f\"Mapping created: {mapping.id} - {mapping.name}\")
            return mapping.dict()
            
        except Exception as e:
            self.logger.error(f\"Failed to create mapping: {e}\")
            return {'error': str(e)}
    
    def get_mapping(self, mapping_id: str) -> Optional[Dict]:
        \"\"\"Lấy mapping\"\"\"
        return self._mappings.get(mapping_id)
    
    def get_all_mappings(self) -> List[Dict]:
        \"\"\"Lấy tất cả mappings\"\"\"
        return list(self._mappings.values())
    
    def update_mapping(self, mapping_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật mapping\"\"\"
        if mapping_id not in self._mappings:
            return None
        
        mapping = self._mappings[mapping_id]
        for key, value in data.items():
            if key in mapping:
                mapping[key] = value
        
        mapping['updated_at'] = datetime.now().isoformat()
        self._save_mappings()
        self.logger.info(f\"Mapping updated: {mapping_id}\")
        return mapping
    
    def delete_mapping(self, mapping_id: str) -> bool:
        \"\"\"Xóa mapping\"\"\"
        if mapping_id in self._mappings:
            del self._mappings[mapping_id]
            self._save_mappings()
            self.logger.info(f\"Mapping deleted: {mapping_id}\")
            return True
        return False
    
    def execute_integration(self, integration_id: str) -> Dict:
        \"\"\"Thực thi tích hợp\"\"\"
        integration = self.get_integration(integration_id)
        if not integration:
            return {'error': 'Integration not found'}
        
        # Update status
        integration['status'] = 'running'
        integration['last_run'] = datetime.now().isoformat()
        integration['run_count'] = integration.get('run_count', 0) + 1
        self._save_integrations()
        
        try:
            # Get data from source
            source_data = self._fetch_source_data(integration)
            
            # Transform data
            transformed_data = self._transform_data(source_data, integration)
            
            # Validate data
            validated_data = self._validate_data(transformed_data, integration)
            
            # Send to target
            result = self._send_to_target(validated_data, integration)
            
            # Update success
            integration['status'] = 'active'
            integration['last_success'] = datetime.now().isoformat()
            integration['success_count'] = integration.get('success_count', 0) + 1
            integration['total_records'] = integration.get('total_records', 0) + len(validated_data)
            
            self._save_integrations()
            self.logger.info(f\"Integration executed: {integration_id}\")
            
            return {
                'success': True,
                'integration_id': integration_id,
                'records': len(validated_data),
                'result': result
            }
            
        except Exception as e:
            integration['status'] = 'error'
            integration['last_error'] = str(e)
            integration['error_count'] = integration.get('error_count', 0) + 1
            
            self._save_integrations()
            self.logger.error(f\"Integration failed: {integration_id} - {e}\")
            
            return {'error': str(e)}
    
    def _fetch_source_data(self, integration: Dict) -> List[Dict]:
        \"\"\"Lấy dữ liệu từ source\"\"\"
        # Giả lập lấy dữ liệu
        return [
            {'id': i, 'name': f'Item {i}', 'value': i * 100}
            for i in range(1, 11)
        ]
    
    def _transform_data(self, data: List[Dict], integration: Dict) -> List[Dict]:
        \"\"\"Transform dữ liệu\"\"\"
        mapping = integration.get('mapping', {})
        transformed = []
        
        for item in data:
            new_item = {}
            for source_field, target_field in mapping.items():
                if source_field in item:
                    new_item[target_field] = item[source_field]
            transformed.append(new_item)
        
        return transformed
    
    def _validate_data(self, data: List[Dict], integration: Dict) -> List[Dict]:
        \"\"\"Validate dữ liệu\"\"\"
        # Giả lập validation
        return data
    
    def _send_to_target(self, data: List[Dict], integration: Dict) -> Dict:
        \"\"\"Gửi dữ liệu đến target\"\"\"
        # Giả lập gửi dữ liệu
        return {
            'status': 'success',
            'records': len(data),
            'target': integration.get('target_system')
        }
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        integrations = self._integrations.values()
        
        return {
            'total_integrations': len(integrations),
            'active_integrations': len([i for i in integrations if i.get('is_active')]),
            'by_type': self._count_by_type(integrations),
            'by_direction': self._count_by_direction(integrations),
            'total_records': sum(i.get('total_records', 0) for i in integrations),
            'total_runs': sum(i.get('run_count', 0) for i in integrations)
        }
    
    def _count_by_type(self, integrations) -> Dict:
        \"\"\"Đếm theo loại\"\"\"
        counts = {}
        for integration in integrations:
            itype = integration.get('integration_type', 'unknown')
            counts[itype] = counts.get(itype, 0) + 1
        return counts
    
    def _count_by_direction(self, integrations) -> Dict:
        \"\"\"Đếm theo hướng\"\"\"
        counts = {}
        for integration in integrations:
            direction = integration.get('direction', 'unknown')
            counts[direction] = counts.get(direction, 0) + 1
        return counts
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'integrations_count': len(self._integrations),
            'mappings_count': len(self._mappings),
            'timestamp': datetime.now().isoformat()
        }
