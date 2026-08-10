\"\"\"
HIGHLIGHT BUILDER - Highlight ket qua tim kiem
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class HighlightBuilder:
    \"\"\"Highlight kết quả tìm kiếm\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("HighlightBuilder initialized")
        return True
    
    def highlight(self, text: str, query: str, pre_tag: str = '<em>', post_tag: str = '</em>') -> str:
        \"\"\"Highlight từ khóa trong text\"\"\"
        if not query:
            return text
        
        highlighted = text
        for word in query.split():
            if word in text:
                highlighted = highlighted.replace(word, f'{pre_tag}{word}{post_tag}')
        
        return highlighted
    
    def highlight_field(self, field: str, query: str) -> str:
        \"\"\"Highlight field\"\"\"
        return self.highlight(field, query)
    
    def highlight_document(self, doc: Dict, query: str) -> Dict:
        \"\"\"Highlight document\"\"\"
        highlighted = doc.copy()
        
        # Highlight title
        if 'title' in doc:
            highlighted['title'] = self.highlight(doc['title'], query)
        
        # Highlight content
        if 'content' in doc:
            highlighted['content'] = self.highlight(doc['content'], query)
        
        # Highlight summary
        if 'summary' in doc:
            highlighted['summary'] = self.highlight(doc['summary'], query)
        
        return highlighted
