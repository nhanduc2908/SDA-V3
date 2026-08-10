\"\"\"
SUMMARIZATION - Tom tat van ban
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re
from collections import Counter


class Summarization:
    \"\"\"Tóm tắt văn bản\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("Summarization initialized")
        return True
    
    def summarize(self, text: str, ratio: float = 0.3, max_sentences: int = 5) -> Dict:
        \"\"\"Tóm tắt văn bản\"\"\"
        # Tách câu
        sentences = self._split_sentences(text)
        
        if len(sentences) <= max_sentences:
            return {
                'summary': text,
                'original_length': len(text),
                'summary_length': len(text),
                'compression_ratio': 1.0,
                'sentences_kept': len(sentences)
            }
        
        # Tính điểm câu
        word_freq = self._get_word_frequency(text)
        sentence_scores = self._score_sentences(sentences, word_freq)
        
        # Chọn câu quan trọng nhất
        num_sentences = max(1, int(len(sentences) * ratio))
        num_sentences = min(num_sentences, max_sentences)
        
        top_sentences = sorted(sentence_scores, key=lambda x: x['score'], reverse=True)[:num_sentences]
        top_sentences = sorted(top_sentences, key=lambda x: x['index'])
        
        summary = ' '.join(s['sentence'] for s in top_sentences)
        
        return {
            'summary': summary,
            'original_length': len(text),
            'summary_length': len(summary),
            'compression_ratio': len(summary) / len(text) if text else 0,
            'sentences_kept': len(top_sentences),
            'total_sentences': len(sentences)
        }
    
    def _split_sentences(self, text: str) -> List[str]:
        \"\"\"Tách câu\"\"\"
        # Tách theo dấu chấm, chấm hỏi, chấm than
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def _get_word_frequency(self, text: str) -> Dict:
        \"\"\"Lấy tần suất từ\"\"\"
        words = re.findall(r'\w+', text.lower())
        stopwords = {'và', 'của', 'để', 'là', 'trong', 'các', 'những', 'một', 'tại', 'có'}
        words = [w for w in words if w not in stopwords and len(w) > 2]
        
        return Counter(words)
    
    def _score_sentences(self, sentences: List[str], word_freq: Dict) -> List[Dict]:
        \"\"\"Tính điểm câu\"\"\"
        scored = []
        
        for idx, sentence in enumerate(sentences):
            words = re.findall(r'\w+', sentence.lower())
            score = sum(word_freq.get(w, 0) for w in words)
            
            # Ưu tiên câu dài hơn
            score *= len(words) / max(len(sentence), 1)
            
            scored.append({
                'index': idx,
                'sentence': sentence,
                'score': score
            })
        
        return scored
