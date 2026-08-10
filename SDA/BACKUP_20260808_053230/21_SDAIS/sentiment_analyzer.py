\"\"\"
SENTIMENT ANALYZER - Phan tich cam xuc
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re


class SentimentAnalyzer:
    \"\"\"Phân tích cảm xúc\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._positive_words = [
            'tốt', 'hay', 'đẹp', 'tuyệt', 'vui', 'hạnh phúc', 'thành công', 'tuyệt vời',
            'xuất sắc', 'hoàn hảo', 'thú vị', 'tích cực', 'hiệu quả', 'chất lượng'
        ]
        self._negative_words = [
            'xấu', 'tệ', 'buồn', 'khó', 'thất bại', 'lỗi', 'kém', 'chán',
            'tồi', 'tệ hại', 'thất vọng', 'tiêu cực', 'vô ích', 'không tốt'
        ]
        self._intensifiers = ['rất', 'quá', 'cực kỳ', 'vô cùng', 'khá', 'hơi']
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("SentimentAnalyzer initialized")
        return True
    
    def analyze(self, text: str) -> Dict:
        \"\"\"Phân tích cảm xúc\"\"\"
        words = text.lower().split()
        
        pos_count = 0
        neg_count = 0
        pos_intensity = 0
        neg_intensity = 0
        
        for i, word in enumerate(words):
            if word in self._positive_words:
                pos_count += 1
                # Kiểm tra intensifier
                if i > 0 and words[i-1] in self._intensifiers:
                    pos_intensity += 2
                else:
                    pos_intensity += 1
            
            elif word in self._negative_words:
                neg_count += 1
                if i > 0 and words[i-1] in self._intensifiers:
                    neg_intensity += 2
                else:
                    neg_intensity += 1
        
        # Tính điểm
        total = pos_intensity + neg_intensity
        score = (pos_intensity - neg_intensity) / total if total > 0 else 0
        
        if score > 0.2:
            sentiment = 'positive'
            confidence = min(abs(score), 1.0)
        elif score < -0.2:
            sentiment = 'negative'
            confidence = min(abs(score), 1.0)
        else:
            sentiment = 'neutral'
            confidence = 1 - abs(score) / 2
        
        return {
            'sentiment': sentiment,
            'score': score,
            'confidence': confidence,
            'positive_words': pos_count,
            'negative_words': neg_count,
            'intensity': {
                'positive': pos_intensity,
                'negative': neg_intensity
            }
        }
    
    def add_positive_word(self, word: str):
        \"\"\"Thêm từ tích cực\"\"\"
        if word not in self._positive_words:
            self._positive_words.append(word)
    
    def add_negative_word(self, word: str):
        \"\"\"Thêm từ tiêu cực\"\"\"
        if word not in self._negative_words:
            self._negative_words.append(word)
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'positive_words': len(self._positive_words),
            'negative_words': len(self._negative_words),
            'intensifiers': len(self._intensifiers)
        }
