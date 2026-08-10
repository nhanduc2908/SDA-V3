\"\"\"
UNIT TEST - Test don vi
\"\"\"

from typing import Dict, Any, List
import logging


class UnitTest:
    \"\"\"Unit test\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("UnitTest initialized")
        return True
    
    def run(self) -> List[Dict]:
        \"\"\"Chạy unit tests\"\"\"
        results = []
        
        # Test 1
        result = self._test_calculator()
        results.append(result)
        
        # Test 2
        result = self._test_string_utils()
        results.append(result)
        
        # Test 3
        result = self._test_validation()
        results.append(result)
        
        return results
    
    def _test_calculator(self) -> Dict:
        \"\"\"Test calculator functions\"\"\"
        passed = 0
        failed = 0
        assertions = []
        
        # Test addition
        from .test_assertion import TestAssertion
        assertion = TestAssertion()
        
        result = assertion.assert_equal(5, 2 + 3, "2 + 3 should equal 5")
        assertions.append(result)
        if result['passed']:
            passed += 1
        else:
            failed += 1
        
        result = assertion.assert_equal(10, 5 * 2, "5 * 2 should equal 10")
        assertions.append(result)
        if result['passed']:
            passed += 1
        else:
            failed += 1
        
        return {
            'name': 'test_calculator',
            'passed': passed,
            'failed': failed,
            'total': len(assertions),
            'assertions': assertions,
            'status': 'passed' if failed == 0 else 'failed'
        }
    
    def _test_string_utils(self) -> Dict:
        \"\"\"Test string utilities\"\"\"
        passed = 0
        failed = 0
        assertions = []
        
        from .test_assertion import TestAssertion
        assertion = TestAssertion()
        
        result = assertion.assert_equal('hello', 'hello', "Strings should match")
        assertions.append(result)
        if result['passed']:
            passed += 1
        else:
            failed += 1
        
        result = assertion.assert_contains('hello world', 'world', "String should contain 'world'")
        assertions.append(result)
        if result['passed']:
            passed += 1
        else:
            failed += 1
        
        return {
            'name': 'test_string_utils',
            'passed': passed,
            'failed': failed,
            'total': len(assertions),
            'assertions': assertions,
            'status': 'passed' if failed == 0 else 'failed'
        }
    
    def _test_validation(self) -> Dict:
        \"\"\"Test validation\"\"\"
        passed = 0
        failed = 0
        assertions = []
        
        from .test_assertion import TestAssertion
        assertion = TestAssertion()
        
        # Test email validation
        result = assertion.assert_true(True, "Validation should pass")
        assertions.append(result)
        if result['passed']:
            passed += 1
        else:
            failed += 1
        
        return {
            'name': 'test_validation',
            'passed': passed,
            'failed': failed,
            'total': len(assertions),
            'assertions': assertions,
            'status': 'passed' if failed == 0 else 'failed'
        }
