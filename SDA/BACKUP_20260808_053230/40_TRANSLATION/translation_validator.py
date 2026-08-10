\"\"\"
TRANSLATION VALIDATOR - Xac thuc dich thuật
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class TranslationValidator:
    \"\"\"Xác thực bản dịch\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("TranslationValidator initialized")
        return True
    
    def validate(self, key: str, value: str, locale: str) -> Dict:
        \"\"\"Xác thực bản dịch\"\"\"
        errors = []
        warnings = []
        
        # Kiểm tra key
        if not key or len(key.strip()) == 0:
            errors.append("Key cannot be empty")
        
        if not re.match(r'^[a-zA-Z0-9_.-]+$', key):
            warnings.append("Key should only contain letters, numbers, dots, underscores, and hyphens")
        
        # Kiểm tra value
        if not value or len(value.strip()) == 0:
            errors.append("Translation value cannot be empty")
        
        # Kiểm tra placeholder
        source_placeholders = self._find_placeholders(key)
        target_placeholders = self._find_placeholders(value)
        
        if source_placeholders != target_placeholders:
            warnings.append(f"Placeholders mismatch: {source_placeholders} vs {target_placeholders}")
        
        # Kiểm tra ngôn ngữ
        if locale == 'vi':
            if not self._is_vietnamese(value):
                warnings.append("Translation may not be in Vietnamese")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'warnings': warnings,
            'has_placeholders': len(source_placeholders) > 0
        }
    
    def _find_placeholders(self, text: str) -> List[str]:
        \"\"\"Tìm placeholder\"\"\"
        return re.findall(r'\{([^}]+)\}', text)
    
    def _is_vietnamese(self, text: str) -> bool:
        \"\"\"Kiểm tra tiếng Việt\"\"\"
        vietnamese_pattern = re.compile(r'[a-zA-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚĂĐĨŨƠƯàáâãèéêìíòóôõùúăđĩũơư]')
        return bool(vietnamese_pattern.search(text))
    
    def validate_all(self, translations: Dict[str, str], locale: str) -> Dict:
        \"\"\"Xác thực tất cả bản dịch\"\"\"
        results = {}
        for key, value in translations.items():
            results[key] = self.validate(key, value, locale)
        
        total = len(results)
        valid = len([r for r in results.values() if r['valid']])
        
        return {
            'total': total,
            'valid': valid,
            'invalid': total - valid,
            'results': results
        }
