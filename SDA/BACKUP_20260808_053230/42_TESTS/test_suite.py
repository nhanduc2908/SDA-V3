\"\"\"
TEST SUITE - Bo test
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class TestSuite:
    \"\"\"Quản lý bộ test\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._suites = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_suites()
        self._initialized = True
        self.logger.info("TestSuite initialized")
        return True
    
    def _load_default_suites(self):
        \"\"\"Tải bộ test mặc định\"\"\"
        from .models.test_suite import TestSuite
        
        default_suites = [
            {
                'name': 'Unit Tests',
                'description': 'Unit tests for core functionality',
                'category': 'unit',
                'tests': ['test_login_success', 'test_login_failed']
            },
            {
                'name': 'API Tests',
                'description': 'API endpoint tests',
                'category': 'api',
                'tests': ['test_api_documents']
            },
            {
                'name': 'Integration Tests',
                'description': 'Integration tests',
                'category': 'integration',
                'tests': ['test_user_create']
            },
            {
                'name': 'Performance Tests',
                'description': 'Performance and load tests',
                'category': 'performance',
                'tests': ['test_search_performance']
            },
            {
                'name': 'Security Tests',
                'description': 'Security and vulnerability tests',
                'category': 'security',
                'tests': ['test_security_auth']
            }
        ]
        
        for suite_data in default_suites:
            suite = TestSuite(
                name=suite_data['name'],
                description=suite_data['description'],
                category=suite_data['category'],
                tests=suite_data['tests'],
                created_by='system'
            )
            self._suites[suite.id] = suite
    
    def create_suite(self, data: Dict) -> Dict:
        \"\"\"Tạo bộ test\"\"\"
        from .models.test_suite import TestSuite
        
        suite = TestSuite(
            name=data.get('name', 'New Suite'),
            description=data.get('description'),
            category=data.get('category', 'unit'),
            tests=data.get('tests', []),
            created_by=data.get('created_by', 'system')
        )
        
        self._suites[suite.id] = suite
        self.logger.info(f"Test suite created: {suite.id}")
        return suite.dict()
    
    def get_suite(self, suite_id: str) -> Optional[Dict]:
        \"\"\"Lấy bộ test\"\"\"
        suite = self._suites.get(suite_id)
        return suite.dict() if suite else None
    
    def get_all_suites(self) -> List[Dict]:
        \"\"\"Lấy tất cả bộ test\"\"\"
        return [s.dict() for s in self._suites.values()]
    
    def add_test_to_suite(self, suite_id: str, test_id: str) -> bool:
        \"\"\"Thêm test vào bộ\"\"\"
        if suite_id not in self._suites:
            return False
        
        suite = self._suites[suite_id]
        if test_id not in suite.tests:
            suite.tests.append(test_id)
            suite.updated_at = datetime.now()
            self.logger.info(f"Test {test_id} added to suite {suite_id}")
            return True
        return False
    
    def remove_test_from_suite(self, suite_id: str, test_id: str) -> bool:
        \"\"\"Xóa test khỏi bộ\"\"\"
        if suite_id not in self._suites:
            return False
        
        suite = self._suites[suite_id]
        if test_id in suite.tests:
            suite.tests.remove(test_id)
            suite.updated_at = datetime.now()
            self.logger.info(f"Test {test_id} removed from suite {suite_id}")
            return True
        return False
    
    def run_suite(self, suite_id: str) -> Dict:
        \"\"\"Chạy bộ test\"\"\"
        suite = self.get_suite(suite_id)
        if not suite:
            return {'error': 'Suite not found'}
        
        from .test_manager import TestManager
        test_manager = TestManager()
        
        results = []
        for test_id in suite.get('tests', []):
            result = test_manager.run_test(test_id)
            results.append(result)
        
        # Tổng hợp kết quả
        passed = sum(1 for r in results if r.get('status') == 'passed')
        failed = sum(1 for r in results if r.get('status') == 'failed')
        skipped = sum(1 for r in results if r.get('status') == 'skipped')
        
        return {
            'suite_id': suite_id,
            'suite_name': suite['name'],
            'total': len(results),
            'passed': passed,
            'failed': failed,
            'skipped': skipped,
            'results': results
        }
