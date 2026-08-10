\"\"\"
TEST MANAGER - Quan ly Test chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
from ..utils.singleton import Singleton


class TestManager(metaclass=Singleton):
    \"\"\"Quản lý Test tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._tests = {}
        self._suites = {}
        self._results = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo Test Manager\"\"\"
        try:
            from .test_runner import TestRunner
            from .test_suite import TestSuite
            from .test_reporter import TestReporter
            
            self.test_runner = TestRunner()
            self.test_suite = TestSuite()
            self.test_reporter = TestReporter()
            
            self.test_runner.initialize()
            self.test_suite.initialize()
            self.test_reporter.initialize()
            
            self._load_default_tests()
            self._initialized = True
            self.logger.info("Test Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Test Manager: {e}")
            return False
    
    def _load_default_tests(self):
        \"\"\"Tải tests mặc định\"\"\"
        from .models.test import Test
        
        default_tests = [
            {
                'name': 'test_login_success',
                'type': 'unit',
                'description': 'Test login with valid credentials',
                'tags': ['auth', 'login']
            },
            {
                'name': 'test_login_failed',
                'type': 'unit',
                'description': 'Test login with invalid credentials',
                'tags': ['auth', 'login']
            },
            {
                'name': 'test_api_documents',
                'type': 'api',
                'description': 'Test API document endpoints',
                'tags': ['api', 'document']
            },
            {
                'name': 'test_user_create',
                'type': 'integration',
                'description': 'Test user creation flow',
                'tags': ['user', 'integration']
            },
            {
                'name': 'test_search_performance',
                'type': 'performance',
                'description': 'Test search response time',
                'tags': ['performance', 'search']
            },
            {
                'name': 'test_security_auth',
                'type': 'security',
                'description': 'Test authentication security',
                'tags': ['security', 'auth']
            }
        ]
        
        for test_data in default_tests:
            test = Test(
                name=test_data['name'],
                description=test_data.get('description'),
                type=test_data['type'],
                tags=test_data.get('tags', []),
                created_by='system'
            )
            self._tests[test.id] = test
    
    def create_test(self, data: Dict) -> Dict:
        \"\"\"Tạo test\"\"\"
        from .models.test import Test
        
        test = Test(
            name=data.get('name', 'New Test'),
            description=data.get('description'),
            type=data.get('type', 'unit'),
            tags=data.get('tags', []),
            created_by=data.get('created_by', 'system')
        )
        
        self._tests[test.id] = test
        self.logger.info(f"Test created: {test.id}")
        return test.dict()
    
    def get_test(self, test_id: str) -> Optional[Dict]:
        \"\"\"Lấy test\"\"\"
        test = self._tests.get(test_id)
        return test.dict() if test else None
    
    def get_all_tests(self, test_type: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả tests\"\"\"
        tests = list(self._tests.values())
        if test_type:
            tests = [t for t in tests if t.type == test_type]
        return [t.dict() for t in tests]
    
    def run_test(self, test_id: str) -> Dict:
        \"\"\"Chạy test\"\"\"
        if test_id not in self._tests:
            return {'error': 'Test not found'}
        
        test = self._tests[test_id]
        result = self.test_runner.run(test)
        
        self._results[test_id] = result
        return result
    
    def run_all_tests(self) -> Dict:
        \"\"\"Chạy tất cả tests\"\"\"
        results = {
            'total': len(self._tests),
            'passed': 0,
            'failed': 0,
            'skipped': 0,
            'results': []
        }
        
        for test_id in self._tests:
            result = self.run_test(test_id)
            results['results'].append(result)
            
            if result['status'] == 'passed':
                results['passed'] += 1
            elif result['status'] == 'failed':
                results['failed'] += 1
            else:
                results['skipped'] += 1
        
        return results
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total = len(self._tests)
        by_type = {}
        
        for test in self._tests.values():
            test_type = test.type
            if test_type not in by_type:
                by_type[test_type] = 0
            by_type[test_type] += 1
        
        return {
            'total_tests': total,
            'by_type': by_type,
            'total_suites': len(self._suites),
            'last_run': datetime.now().isoformat()
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'test_manager': self._initialized,
            'test_runner': hasattr(self, 'test_runner'),
            'test_suite': hasattr(self, 'test_suite'),
            'test_reporter': hasattr(self, 'test_reporter')
        }
