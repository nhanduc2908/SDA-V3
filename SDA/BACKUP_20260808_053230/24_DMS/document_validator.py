\"\"\"
DOCUMENT VALIDATOR - Xac thuc tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class DocumentValidator:
    \"\"\"Xác thực tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DocumentValidator initialized")
        return True
    
    def validate(self, document: Dict) -> Dict:
        \"\"\"Xác thực tài liệu\"\"\"
        errors = []
        
        # Kiểm tra required fields
        required_fields = ['name', 'title', 'filename']
        for field in required_fields:
            if not document.get(field):
                errors.append(f"Field '{field}' is required")
        
        # Kiểm tra file name
        filename = document.get('filename', '')
        if filename:
            if not re.match(r'^[a-zA-Z0-9_.-]+$', filename):
                errors.append("Invalid filename")
        
        # Kiểm tra file size
        file_size = document.get('file_size', 0)
        if file_size > 100 * 1024 * 1024:  # 100MB
            errors.append("File size too large (max 100MB)")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors
        }
    
    def validate_batch(self, documents: List[Dict]) -> List[Dict]:
        \"\"\"Xác thực nhiều tài liệu\"\"\"
        results = []
        for doc in documents:
            result = self.validate(doc)
            results.append({
                'document': doc.get('name'),
                'valid': result['valid'],
                'errors': result['errors']
            })
        return results
