\"\"\"
RELEVANCE SCORER - Tinh diem lien quan
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import math


class RelevanceScorer:
    \"\"\"Tính điểm liên quan\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("RelevanceScorer initialized")
        return True
    
    def score(self, document: Dict, query: Dict) -> float:
        \"\"\"Tính điểm liên quan\"\"\"
        score = 0.0
        
        # TF-IDF scoring
        query_terms = query.get('text', '').split()
        content = document.get('content', '')
        title = document.get('title', '')
        
        for term in query_terms:
            # Title boost
            if term in title:
                score += 2.0
            
            # Content boost
            if term in content:
                # TF
                tf = content.count(term) / len(content.split())
                score += tf * 1.0
            
            # Tags boost
            tags = document.get('tags', [])
            for tag in tags:
                if term in tag:
                    score += 1.5
        
        # Boost by document weight
        score *= document.get('boost', 1.0)
        
        # Normalize
        if len(query_terms) > 0:
            score = score / len(query_terms)
        
        return score
    
    def score_batch(self, documents: List[Dict], query: Dict) -> List[Dict]:
        \"\"\"Tính điểm cho nhiều tài liệu\"\"\"
        results = []
        for doc in documents:
            score = self.score(doc, query)
            results.append({
                **doc,
                'score': score
            })
        
        # Sắp xếp theo score
        results.sort(key=lambda x: x['score'], reverse=True)
        return results
    
    def calculate_boost(self, doc: Dict) -> float:
        \"\"\"Tính boost\"\"\"
        boost = 1.0
        
        # Boost based on date
        if 'created_at' in doc:
            # Newer documents get higher boost
            boost *= 1.1
        
        # Boost based on type
        doc_type = doc.get('type', '')
        if doc_type == 'official':
            boost *= 1.2
        
        return boost
