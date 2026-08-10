\"\"\"
FEEDBACK MANAGER - Quan ly phan hoi
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class FeedbackManager:
    \"\"\"Quản lý phản hồi\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._feedbacks = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FeedbackManager initialized")
        return True
    
    def add_feedback(self, article_id: str, data: Dict) -> Dict:
        \"\"\"Thêm phản hồi\"\"\"
        feedback_id = str(uuid.uuid4())[:8]
        
        feedback = {
            'id': feedback_id,
            'article_id': article_id,
            'user': data.get('user', 'anonymous'),
            'type': data.get('type', 'comment'),  # comment, rating, suggestion
            'content': data.get('content', ''),
            'rating': data.get('rating'),  # 1-5
            'created_at': datetime.now().isoformat(),
            'status': data.get('status', 'active'),
            'replies': []
        }
        
        self._feedbacks[feedback_id] = feedback
        
        # Cập nhật số comment/like cho article
        from .article_manager import ArticleManager
        article_manager = ArticleManager()
        
        if data.get('type') == 'comment':
            article_manager.update_article(article_id, {'comments': self._get_comment_count(article_id) + 1})
        elif data.get('type') == 'rating':
            # Update rating
            pass
        
        self.logger.info(f"Feedback added: {feedback_id}")
        return feedback
    
    def _get_comment_count(self, article_id: str) -> int:
        \"\"\"Lấy số comment\"\"\"
        return len([f for f in self._feedbacks.values() if f['article_id'] == article_id and f['type'] == 'comment'])
    
    def get_feedback(self, article_id: str) -> List[Dict]:
        \"\"\"Lấy phản hồi của bài viết\"\"\"
        return [f for f in self._feedbacks.values() if f['article_id'] == article_id]
    
    def get_rating(self, article_id: str) -> Dict:
        \"\"\"Lấy đánh giá\"\"\"
        ratings = [f['rating'] for f in self._feedbacks.values() 
                   if f['article_id'] == article_id and f['type'] == 'rating' and f['rating']]
        
        if not ratings:
            return {'average': 0, 'count': 0}
        
        return {
            'average': sum(ratings) / len(ratings),
            'count': len(ratings),
            'distribution': {
                '5': len([r for r in ratings if r == 5]),
                '4': len([r for r in ratings if r == 4]),
                '3': len([r for r in ratings if r == 3]),
                '2': len([r for r in ratings if r == 2]),
                '1': len([r for r in ratings if r == 1])
            }
        }
    
    def delete_feedback(self, feedback_id: str) -> bool:
        \"\"\"Xóa phản hồi\"\"\"
        if feedback_id in self._feedbacks:
            del self._feedbacks[feedback_id]
            self.logger.info(f"Feedback deleted: {feedback_id}")
            return True
        return False
