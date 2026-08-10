\"\"\"
NLP ENGINE - Natural Language Processing Engine
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re
import json


class NPLEngine:
    \"\"\"NLP Engine - Xử lý ngôn ngữ tự nhiên\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._stopwords = set(['và', 'của', 'để', 'là', 'trong', 'các', 'những', 'một'])
        self._patterns = {}
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_patterns()
        self._initialized = True
        self.logger.info("NLP Engine initialized")
        return True
    
    def _load_patterns(self):
        \"\"\"Tải patterns\"\"\"
        self._patterns = {
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'phone': r'\b(0[0-9]{9,11})\b',
            'date': r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b',
            'url': r'https?://[^\s]+',
            'money': r'\b\d{1,3}(?:,\d{3})*(?:\.\d{2})?\s?(VND|USD|EUR)\b'
        }
    
    def analyze(self, text: str, analysis_type: str = "general") -> Dict:
        \"\"\"Phân tích văn bản\"\"\"
        if analysis_type == "general":
            return self._general_analysis(text)
        elif analysis_type == "sentiment":
            return self._sentiment_analysis(text)
        elif analysis_type == "entities":
            return self._entity_extraction(text)
        elif analysis_type == "keywords":
            return self._keyword_extraction(text)
        else:
            return {'error': f'Analysis type {analysis_type} not supported'}
    
    def _general_analysis(self, text: str) -> Dict:
        \"\"\"Phân tích tổng quát\"\"\"
        words = self._tokenize(text)
        sentences = self._split_sentences(text)
        
        return {
            'word_count': len(words),
            'sentence_count': len(sentences),
            'char_count': len(text),
            'avg_word_length': sum(len(w) for w in words) / len(words) if words else 0,
            'unique_words': len(set(words)),
            'stopwords_count': len([w for w in words if w.lower() in self._stopwords])
        }
    
    def _sentiment_analysis(self, text: str) -> Dict:
        \"\"\"Phân tích cảm xúc\"\"\"
        # Giả lập phân tích cảm xúc
        positive_words = ['tốt', 'hay', 'đẹp', 'tuyệt', 'vui', 'hạnh phúc']
        negative_words = ['xấu', 'tệ', 'buồn', 'khó', 'thất bại', 'lỗi']
        
        words = self._tokenize(text)
        pos_count = sum(1 for w in words if w.lower() in positive_words)
        neg_count = sum(1 for w in words if w.lower() in negative_words)
        
        if pos_count > neg_count:
            sentiment = 'positive'
            score = pos_count / (pos_count + neg_count + 1)
        elif neg_count > pos_count:
            sentiment = 'negative'
            score = -neg_count / (pos_count + neg_count + 1)
        else:
            sentiment = 'neutral'
            score = 0
        
        return {
            'sentiment': sentiment,
            'score': score,
            'positive_words': pos_count,
            'negative_words': neg_count,
            'neutral_words': len(words) - pos_count - neg_count
        }
    
    def _entity_extraction(self, text: str) -> Dict:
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
        
        return {
            'entities': entities,
            'count': len(entities)
        }
    
    def _keyword_extraction(self, text: str) -> Dict:
        \"\"\"Trích xuất từ khóa\"\"\"
        words = self._tokenize(text)
        
        # Loại bỏ stopwords
        filtered_words = [w for w in words if w.lower() not in self._stopwords and len(w) > 2]
        
        # Đếm tần suất
        word_freq = {}
        for word in filtered_words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        # Sắp xếp theo tần suất
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        
        return {
            'keywords': sorted_words[:10],
            'total_keywords': len(filtered_words),
            'unique_keywords': len(word_freq)
        }
    
    def _tokenize(self, text: str) -> List[str]:
        \"\"\"Tách từ\"\"\"
        # Đơn giản: tách theo khoảng trắng
        return text.split()
    
    def _split_sentences(self, text: str) -> List[str]:
        \"\"\"Tách câu\"\"\"
        # Đơn giản: tách theo dấu chấm
        return [s.strip() for s in text.split('.') if s.strip()]
    
    def get_stopwords(self) -> List[str]:
        \"\"\"Lấy stopwords\"\"\"
        return list(self._stopwords)
    
    def get_patterns(self) -> Dict:
        \"\"\"Lấy patterns\"\"\"
        return self._patterns
