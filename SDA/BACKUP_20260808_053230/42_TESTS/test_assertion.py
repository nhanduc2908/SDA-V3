\"\"\"
TEST ASSERTION - Assertion cho test
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class TestAssertion:
    \"\"\"Assertion cho test\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._assertions = []
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TestAssertion initialized")
        return True
    
    def assert_equal(self, expected, actual, message: str = None) -> Dict:
        \"\"\"Kiểm tra bằng nhau\"\"\"
        passed = expected == actual
        return {
            'type': 'equal',
            'expected': expected,
            'actual': actual,
            'passed': passed,
            'message': message or f"Expected {expected} but got {actual}"
        }
    
    def assert_not_equal(self, expected, actual, message: str = None) -> Dict:
        \"\"\"Kiểm tra khác nhau\"\"\"
        passed = expected != actual
        return {
            'type': 'not_equal',
            'expected': expected,
            'actual': actual,
            'passed': passed,
            'message': message or f"Expected {expected} but got {actual}"
        }
    
    def assert_true(self, value, message: str = None) -> Dict:
        \"\"\"Kiểm tra True\"\"\"
        passed = bool(value) is True
        return {
            'type': 'true',
            'value': value,
            'passed': passed,
            'message': message or f"Expected True but got {value}"
        }
    
    def assert_false(self, value, message: str = None) -> Dict:
        \"\"\"Kiểm tra False\"\"\"
        passed = bool(value) is False
        return {
            'type': 'false',
            'value': value,
            'passed': passed,
            'message': message or f"Expected False but got {value}"
        }
    
    def assert_contains(self, container, item, message: str = None) -> Dict:
        \"\"\"Kiểm tra chứa\"\"\"
        passed = item in container
        return {
            'type': 'contains',
            'container': container,
            'item': item,
            'passed': passed,
            'message': message or f"Container does not contain {item}"
        }
    
    def assert_gt(self, value1, value2, message: str = None) -> Dict:
        \"\"\"Kiểm tra lớn hơn\"\"\"
        passed = value1 > value2
        return {
            'type': 'gt',
            'value1': value1,
            'value2': value2,
            'passed': passed,
            'message': message or f"{value1} is not greater than {value2}"
        }
    
    def assert_lt(self, value1, value2, message: str = None) -> Dict:
        \"\"\"Kiểm tra nhỏ hơn\"\"\"
        passed = value1 < value2
        return {
            'type': 'lt',
            'value1': value1,
            'value2': value2,
            'passed': passed,
            'message': message or f"{value1} is not less than {value2}"
        }
    
    def assert_is_none(self, value, message: str = None) -> Dict:
        \"\"\"Kiểm tra None\"\"\"
        passed = value is None
        return {
            'type': 'is_none',
            'value': value,
            'passed': passed,
            'message': message or f"Expected None but got {value}"
        }
    
    def assert_is_not_none(self, value, message: str = None) -> Dict:
        \"\"\"Kiểm tra không None\"\"\"
        passed = value is not None
        return {
            'type': 'is_not_none',
            'value': value,
            'passed': passed,
            'message': message or f"Expected not None but got {value}"
        }
    
    def assert_has_key(self, obj, key, message: str = None) -> Dict:
        \"\"\"Kiểm tra có key\"\"\"
        passed = key in obj
        return {
            'type': 'has_key',
            'obj': obj,
            'key': key,
            'passed': passed,
            'message': message or f"Object does not have key {key}"
        }
    
    def run_assertions(self, assertions: List[Dict]) -> Dict:
        \"\"\"Chạy nhiều assertions\"\"\"
        results = []
        passed = 0
        failed = 0
        
        for assertion in assertions:
            result = self._run_single_assertion(assertion)
            results.append(result)
            if result['passed']:
                passed += 1
            else:
                failed += 1
        
        return {
            'total': len(assertions),
            'passed': passed,
            'failed': failed,
            'results': results
        }
    
    def _run_single_assertion(self, assertion: Dict) -> Dict:
        \"\"\"Chạy một assertion\"\"\"
        assert_type = assertion.get('type')
        method = getattr(self, f'assert_{assert_type}', None)
        
        if not method:
            return {
                'type': assert_type,
                'passed': False,
                'message': f"Unknown assertion type: {assert_type}"
            }
        
        return method(
            assertion.get('expected'),
            assertion.get('actual'),
            assertion.get('message')
        )
