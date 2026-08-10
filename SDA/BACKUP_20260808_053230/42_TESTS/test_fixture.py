\"\"\"
TEST FIXTURE - Fixture cho test
\"\"\"

from typing import Dict, Any, Optional
import logging
import uuid


class TestFixture:
    \"\"\"Tạo fixture cho test\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._fixtures = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_fixtures()
        self._initialized = True
        self.logger.info("TestFixture initialized")
        return True
    
    def _load_default_fixtures(self):
        \"\"\"Tải fixture mặc định\"\"\"
        self._fixtures = {
            'user': {
                'username': 'fixture_user',
                'email': 'fixture@example.com',
                'password': 'Fixture@123',
                'role': 'user',
                'is_active': True
            },
            'admin': {
                'username': 'fixture_admin',
                'email': 'fixture_admin@example.com',
                'password': 'FixtureAdmin@123',
                'role': 'admin',
                'is_active': True
            },
            'document': {
                'title': 'Fixture Document',
                'content': 'This is a fixture document',
                'type': 'pdf',
                'status': 'draft'
            },
            'project': {
                'name': 'Fixture Project',
                'description': 'Project created from fixture',
                'status': 'active'
            }
        }
    
    def get_fixture(self, name: str) -> Optional[Dict]:
        \"\"\"Lấy fixture\"\"\"
        return self._fixtures.get(name)
    
    def get_all_fixtures(self) -> Dict:
        \"\"\"Lấy tất cả fixtures\"\"\"
        return self._fixtures
    
    def add_fixture(self, name: str, data: Dict) -> bool:
        \"\"\"Thêm fixture\"\"\"
        if name in self._fixtures:
            return False
        
        self._fixtures[name] = data
        self.logger.info(f"Fixture added: {name}")
        return True
    
    def create_from_fixture(self, name: str, overrides: Dict = None) -> Dict:
        \"\"\"Tạo đối tượng từ fixture\"\"\"
        fixture = self.get_fixture(name)
        if not fixture:
            return {'error': 'Fixture not found'}
        
        # Tạo bản sao với override
        obj = fixture.copy()
        if overrides:
            obj.update(overrides)
        
        # Thêm id nếu chưa có
        if 'id' not in obj:
            obj['id'] = f"{name}_{uuid.uuid4().hex[:6]}"
        
        return obj
    
    def create_many(self, name: str, count: int, overrides: Dict = None) -> List[Dict]:
        \"\"\"Tạo nhiều đối tượng từ fixture\"\"\"
        results = []
        for i in range(count):
            obj = self.create_from_fixture(name, overrides)
            if obj:
                obj['index'] = i
                results.append(obj)
        return results
