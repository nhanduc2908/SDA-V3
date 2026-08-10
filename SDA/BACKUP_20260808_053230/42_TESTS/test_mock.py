\"\"\"
TEST MOCK - Mock data cho test
\"\"\"

from typing import Dict, Any, Optional
import logging
import json


class TestMock:
    \"\"\"Tạo mock data\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._mocks = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_mocks()
        self._initialized = True
        self.logger.info("TestMock initialized")
        return True
    
    def _load_default_mocks(self):
        \"\"\"Tải mock mặc định\"\"\"
        self._mocks = {
            'user': {
                'id': 'mock_user_1',
                'username': 'mock_user',
                'email': 'mock@example.com',
                'role': 'user',
                'created_at': '2024-01-01T00:00:00'
            },
            'admin': {
                'id': 'mock_admin_1',
                'username': 'mock_admin',
                'email': 'admin@example.com',
                'role': 'admin',
                'created_at': '2024-01-01T00:00:00'
            },
            'document': {
                'id': 'mock_doc_1',
                'title': 'Mock Document',
                'content': 'This is a mock document for testing',
                'type': 'pdf',
                'status': 'published'
            },
            'api_response': {
                'success': True,
                'code': 1000,
                'message': 'Success',
                'data': {}
            },
            'api_error': {
                'success': False,
                'code': 2000,
                'message': 'Error occurred',
                'errors': []
            }
        }
    
    def get_mock(self, name: str) -> Optional[Dict]:
        \"\"\"Lấy mock\"\"\"
        return self._mocks.get(name)
    
    def get_all_mocks(self) -> Dict:
        \"\"\"Lấy tất cả mocks\"\"\"
        return self._mocks
    
    def add_mock(self, name: str, data: Dict) -> bool:
        \"\"\"Thêm mock\"\"\"
        if name in self._mocks:
            return False
        
        self._mocks[name] = data
        self.logger.info(f"Mock added: {name}")
        return True
    
    def update_mock(self, name: str, data: Dict) -> bool:
        \"\"\"Cập nhật mock\"\"\"
        if name not in self._mocks:
            return False
        
        self._mocks[name].update(data)
        self.logger.info(f"Mock updated: {name}")
        return True
    
    def delete_mock(self, name: str) -> bool:
        \"\"\"Xóa mock\"\"\"
        if name in self._mocks:
            del self._mocks[name]
            self.logger.info(f"Mock deleted: {name}")
            return True
        return False
    
    def to_json(self) -> str:
        \"\"\"Chuyển sang JSON\"\"\"
        return json.dumps(self._mocks, ensure_ascii=False, indent=2)
