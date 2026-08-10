\"\"\"
REVIEW MANAGER - Quan ly duyet bai
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class ReviewManager:
    \"\"\"Quản lý duyệt bài\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._reviews = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ReviewManager initialized")
        return True
    
    def submit_for_review(self, article_id: str, data: Dict) -> Dict:
        \"\"\"Gửi duyệt bài\"\"\"
        review_id = str(uuid.uuid4())[:8]
        
        review = {
            'id': review_id,
            'article_id': article_id,
            'submitted_by': data.get('submitted_by', 'system'),
            'submitted_at': datetime.now().isoformat(),
            'reviewers': data.get('reviewers', []),
            'status': 'pending',
            'comments': [],
            'decision': None,
            'decided_at': None,
            'decided_by': None
        }
        
        self._reviews[review_id] = review
        self.logger.info(f"Review submitted: {review_id}")
        return review
    
    def approve(self, review_id: str, reviewer: str, comment: str = None) -> Optional[Dict]:
        \"\"\"Phê duyệt\"\"\"
        if review_id not in self._reviews:
            return None
        
        review = self._reviews[review_id]
        review['status'] = 'approved'
        review['decision'] = 'approve'
        review['decided_at'] = datetime.now().isoformat()
        review['decided_by'] = reviewer
        
        if comment:
            review['comments'].append({
                'user': reviewer,
                'comment': comment,
                'timestamp': datetime.now().isoformat()
            })
        
        # Cập nhật article
        from .article_manager import ArticleManager
        article_manager = ArticleManager()
        article_manager.publish_article(review['article_id'])
        
        self.logger.info(f"Review approved: {review_id}")
        return review
    
    def reject(self, review_id: str, reviewer: str, reason: str) -> Optional[Dict]:
        \"\"\"Từ chối\"\"\"
        if review_id not in self._reviews:
            return None
        
        review = self._reviews[review_id]
        review['status'] = 'rejected'
        review['decision'] = 'reject'
        review['decided_at'] = datetime.now().isoformat()
        review['decided_by'] = reviewer
        review['rejection_reason'] = reason
        
        self.logger.info(f"Review rejected: {review_id}")
        return review
    
    def get_reviews(self, status: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách reviews\"\"\"
        reviews = list(self._reviews.values())
        if status:
            reviews = [r for r in reviews if r['status'] == status]
        return reviews
    
    def get_review(self, review_id: str) -> Optional[Dict]:
        \"\"\"Lấy review\"\"\"
        return self._reviews.get(review_id)
    
    def get_article_reviews(self, article_id: str) -> List[Dict]:
        \"\"\"Lấy reviews của bài viết\"\"\"
        return [r for r in self._reviews.values() if r['article_id'] == article_id]
    
    def add_comment(self, review_id: str, user: str, comment: str) -> Optional[Dict]:
        \"\"\"Thêm comment\"\"\"
        if review_id not in self._reviews:
            return None
        
        review = self._reviews[review_id]
        review['comments'].append({
            'user': user,
            'comment': comment,
            'timestamp': datetime.now().isoformat()
        })
        
        self.logger.info(f"Comment added to review: {review_id}")
        return review
