\"\"\"
ENTITY EXTRACTOR - Trich xuat thuc the
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class EntityExtractor:
    \"\"\"Trích xuất thực thể\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._patterns = {
            'PERSON': r'\b[A-Z][a-z]+ [A-Z][a-z]+\b',
            'ORGANIZATION': r'\b[A-Z][a-z]+ (Corporation|Inc|Ltd|Company|Group)\b',
            'EMAIL': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'PHONE': r'\b(0[0-9]{9,11})\b',
            'DATE': r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b',
            'URL': r'https?://[^\s]+',
            'MONEY': r'\b\d{1,3}(?:,\d{3})*(?:\.\d{2})?\s?(VND|USD|EUR)\b',
            'ADDRESS': r'\d+\s+[A-Za-z\s]+,\s+[A-Za-z\s]+'
        }
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("EntityExtractor initialized")
        return True
    
    def extract(self, text: str) -> Dict:
        \"\"\"Trích xuất thực thể\"\"\"
        entities = []
        
        for entity_type, pattern in self._patterns.items():
            matches = re.findall(pattern, text)
            for match in matches:
                entities.append({
                    'type': entity_type,
                    'value': match,
                    'confidence': 0.85
                })
        
        # Phân loại theo nhóm
        grouped = {}
        for entity in entities:
            entity_type = entity['type']
            if entity_type not in grouped:
                grouped[entity_type] = []
            grouped[entity_type].append(entity['value'])
        
        return {
            'entities': entities,
            'grouped': grouped,
            'total': len(entities)
        }
    
    def add_pattern(self, name: str, pattern: str) -> bool:
        \"\"\"Thêm pattern\"\"\"
        if name in self._patterns:
            return False
        
        self._patterns[name] = pattern
        self.logger.info(f"Pattern added: {name}")
        return True
    
    def get_patterns(self) -> Dict:
        \"\"\"Lấy patterns\"\"\"
        return self._patterns
