\"\"\"
QUERY PARSER - Phan tich truy van tim kiem
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class QueryParser:
    \"\"\"Phân tích truy vấn tìm kiếm\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._operators = {
            'AND': 'AND',
            'OR': 'OR',
            'NOT': 'NOT',
            '+': 'MUST',
            '-': 'MUST_NOT'
        }
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("QueryParser initialized")
        return True
    
    def parse(self, query_text: str) -> Dict:
        \"\"\"Phân tích truy vấn\"\"\"
        # Tách các token
        tokens = self._tokenize(query_text)
        
        # Phân tích operators
        parsed = {
            'must': [],
            'should': [],
            'must_not': [],
            'phrase': []
        }
        
        i = 0
        while i < len(tokens):
            token = tokens[i]
            
            # Kiểm tra operator
            if token in self._operators:
                operator = self._operators[token]
                if i + 1 < len(tokens):
                    value = tokens[i + 1]
                    
                    if operator == 'MUST':
                        parsed['must'].append(value)
                    elif operator == 'MUST_NOT':
                        parsed['must_not'].append(value)
                    else:
                        parsed['should'].append(value)
                    
                    i += 2
                    continue
            
            # Phrase
            if token.startswith('"') and token.endswith('"'):
                parsed['phrase'].append(token[1:-1])
            else:
                parsed['should'].append(token)
            
            i += 1
        
        return parsed
    
    def _tokenize(self, text: str) -> List[str]:
        \"\"\"Tách token\"\"\"
        # Tìm các phrase
        phrases = re.findall(r'"[^"]*"', text)
        for phrase in phrases:
            text = text.replace(phrase, f' {phrase} ')
        
        # Tách theo khoảng trắng
        tokens = text.split()
        return tokens
    
    def extract_keywords(self, query_text: str) -> List[str]:
        \"\"\"Trích xuất từ khóa\"\"\"
        # Loại bỏ operators và phrase
        tokens = self._tokenize(query_text)
        
        keywords = []
        for token in tokens:
            if token not in self._operators:
                if not token.startswith('"') or not token.endswith('"'):
                    keywords.append(token)
        
        return keywords
