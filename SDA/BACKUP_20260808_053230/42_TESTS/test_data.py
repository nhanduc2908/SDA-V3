\"\"\"
TEST DATA - Du lieu test
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json
import uuid


class TestData:
    \"\"\"Quản lý dữ liệu test\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._data = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_data()
        self._initialized = True
        self.logger.info("TestData initialized")
        return True
    
    def _load_default_data(self):
        \"\"\"Tải dữ liệu mặc định\"\"\"
        self._data = {
            'users': [
                {'id': 'user_1', 'username': 'test_user', 'email': 'test@example.com', 'password': 'Test@123'},
                {'id': 'user_2', 'username': 'admin', 'email': 'admin@example.com', 'password': 'Admin@123'}
            ],
            'documents': [
                {'id': 'doc_1', 'title': 'Test Document 1', 'content': 'Content 1'},
                {'id': 'doc_2', 'title': 'Test Document 2', 'content': 'Content 2'}
            ],
            'configs': [
                {'key': 'test_key', 'value': 'test_value'},
                {'key': 'api_timeout', 'value': 30}
            ]
        }
    
    def get_data(self, key: str) -> Optional[List]:
        \"\"\"Lấy dữ liệu\"\"\"
        return self._data.get(key)
    
    def get_all_data(self) -> Dict:
        \"\"\"Lấy tất cả dữ liệu\"\"\"
        return self._data
    
    def add_data(self, key: str, data: List) -> bool:
        \"\"\"Thêm dữ liệu\"\"\"
        if key in self._data:
            return False
        
        self._data[key] = data
        self.logger.info(f"Data added: {key}")
        return True
    
    def add_item(self, key: str, item: Dict) -> bool:
        \"\"\"Thêm item vào dữ liệu\"\"\"
        if key not in self._data:
            self._data[key] = []
        
        if 'id' not in item:
            item['id'] = f"{key}_{uuid.uuid4().hex[:6]}"
        
        self._data[key].append(item)
        self.logger.info(f"Item added to {key}")
        return True
    
    def clear_data(self, key: str = None) -> bool:
        \"\"\"Xóa dữ liệu\"\"\"
        if key:
            if key in self._data:
                self._data[key] = []
                self.logger.info(f"Data cleared: {key}")
                return True
            return False
        else:
            self._data = {}
            self.logger.info("All data cleared")
            return True
    
    def to_json(self) -> str:
        \"\"\"Chuyển sang JSON\"\"\"
        return json.dumps(self._data, ensure_ascii=False, indent=2)
    
    def from_json(self, json_str: str) -> bool:
        \"\"\"Tải từ JSON\"\"\"
        try:
            self._data = json.loads(json_str)
            self.logger.info("Data loaded from JSON")
            return True
        except Exception as e:
            self.logger.error(f"Failed to load JSON: {e}")
            return False
