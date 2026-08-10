\"\"\"
SCRIPTS VALIDATOR - Validator script
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class ScriptsValidator:
    \"\"\"Validator script\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._validators = {}
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._validators = {
            'python': self._validate_python,
            'javascript': self._validate_javascript,
            'bash': self._validate_bash,
            'sql': self._validate_sql,
            'groovy': self._validate_groovy,
            'powershell': self._validate_powershell
        }
        self._initialized = True
        self.logger.info("ScriptsValidator initialized")
        return True
    
    def validate(self, script: Dict) -> Dict:
        \"\"\"Validate script\"\"\"
        language = script.get('language')
        content = script.get('content')
        
        validator = self._validators.get(language)
        if not validator:
            return {'valid': False, 'error': f'Unsupported language: {language}'}
        
        try:
            result = validator(content)
            return {'valid': True, 'result': result}
        except Exception as e:
            return {'valid': False, 'error': str(e)}
    
    def _validate_python(self, content: str) -> bool:
        \"\"\"Validate Python\"\"\"
        # Kiểm tra cú pháp cơ bản
        try:
            compile(content, '<string>', 'exec')
            return True
        except SyntaxError as e:
            raise Exception(f"Syntax error: {e}")
    
    def _validate_javascript(self, content: str) -> bool:
        \"\"\"Validate JavaScript\"\"\"
        # Giả lập validate JavaScript
        return True
    
    def _validate_bash(self, content: str) -> bool:
        \"\"\"Validate Bash\"\"\"
        # Giả lập validate Bash
        return True
    
    def _validate_sql(self, content: str) -> bool:
        \"\"\"Validate SQL\"\"\"
        # Giả lập validate SQL
        return True
    
    def _validate_groovy(self, content: str) -> bool:
        \"\"\"Validate Groovy\"\"\"
        # Giả lập validate Groovy
        return True
    
    def _validate_powershell(self, content: str) -> bool:
        \"\"\"Validate PowerShell\"\"\"
        # Giả lập validate PowerShell
        return True
    
    def validate_parameters(self, script: Dict, params: Dict) -> Dict:
        \"\"\"Validate parameters\"\"\"
        required_params = []
        for param in script.get('parameters', []):
            if param.get('required'):
                required_params.append(param.get('name'))
        
        missing = []
        for required in required_params:
            if required not in params:
                missing.append(required)
        
        if missing:
            return {'valid': False, 'missing': missing}
        
        return {'valid': True}
    
    def get_languages(self) -> List[str]:
        \"\"\"Lấy danh sách ngôn ngữ hỗ trợ\"\"\"
        return list(self._validators.keys())
