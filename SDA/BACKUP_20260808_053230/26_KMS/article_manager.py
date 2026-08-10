\"\"\"
ARTICLE MANAGER - Quan ly bai viet
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
import re


class ArticleManager:
    \"\"\"Quản lý bài viết\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._articles = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("ArticleManager initialized")
        return True
    
    def create_article(self, data: Dict) -> Dict:
        \"\"\"Tạo bài viết mới\"\"\"
        from .models.article import Article
        
        article_id = data.get('id') or str(uuid.uuid4())[:8]
        title = data.get('title', 'Untitled')
        slug = data.get('slug') or self._generate_slug(title)
        
        article = Article(
            id=article_id,
            title=title,
            slug=slug,
            content=data.get('content', ''),
            summary=data.get('summary', ''),
            author=data.get('author', 'system'),
            author_id=data.get('author_id'),
            category=data.get('category', 'uncategorized'),
            tags=data.get('tags', []),
            status=data.get('status', 'draft'),
            is_featured=data.get('is_featured', False),
            is_pinned=data.get('is_pinned', False),
            seo_title=data.get('seo_title', ''),
            seo_description=data.get('seo_description', ''),
            seo_keywords=data.get('seo_keywords', []),
            is_public=data.get('is_public', True),
            allowed_roles=data.get('allowed_roles', [])
        )
        
        self._articles[article_id] = article
        self.logger.info(f"Article created: {article_id}")
        return article.dict()
    
    def _generate_slug(self, title: str) -> str:
        \"\"\"Tạo slug từ title\"\"\"
        slug = title.lower()
        slug = re.sub(r'[^a-z0-9]+', '-', slug)
        slug = slug.strip('-')
        return slug
    
    def get_article(self, article_id: str) -> Optional[Dict]:
        \"\"\"Lấy bài viết\"\"\"
        article = self._articles.get(article_id)
        if article:
            article.views += 1
        return article.dict() if article else None
    
    def get_article_by_slug(self, slug: str) -> Optional[Dict]:
        \"\"\"Lấy bài viết theo slug\"\"\"
        for article in self._articles.values():
            if article.slug == slug:
                article.views += 1
                return article.dict()
        return None
    
    def get_all_articles(self, status: str = None) -> List[Dict]:
        \"\"\"Lấy tất cả bài viết\"\"\"
        articles = list(self._articles.values())
        if status:
            articles = [a for a in articles if a.status == status]
        return [a.dict() for a in articles]
    
    def update_article(self, article_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật bài viết\"\"\"
        if article_id not in self._articles:
            return None
        
        article = self._articles[article_id]
        for key, value in data.items():
            if hasattr(article, key):
                setattr(article, key, value)
        
        article.updated_at = datetime.now()
        
        # Tạo phiên bản mới
        if 'version' in data:
            article.version = str(float(article.version) + 1)
        
        self.logger.info(f"Article updated: {article_id}")
        return article.dict()
    
    def delete_article(self, article_id: str) -> bool:
        \"\"\"Xóa bài viết\"\"\"
        if article_id in self._articles:
            del self._articles[article_id]
            self.logger.info(f"Article deleted: {article_id}")
            return True
        return False
    
    def publish_article(self, article_id: str) -> Optional[Dict]:
        \"\"\"Xuất bản bài viết\"\"\"
        return self.update_article(article_id, {
            'status': 'published',
            'published_at': datetime.now().isoformat()
        })
    
    def unpublish_article(self, article_id: str) -> Optional[Dict]:
        \"\"\"Hủy xuất bản\"\"\"
        return self.update_article(article_id, {
            'status': 'draft',
            'published_at': None
        })
    
    def get_featured_articles(self, limit: int = 5) -> List[Dict]:
        \"\"\"Lấy bài viết nổi bật\"\"\"
        articles = [a for a in self._articles.values() if a.is_featured and a.status == 'published']
        articles.sort(key=lambda x: x.views, reverse=True)
        return [a.dict() for a in articles[:limit]]
    
    def get_popular_articles(self, limit: int = 5) -> List[Dict]:
        \"\"\"Lấy bài viết phổ biến\"\"\"
        articles = [a for a in self._articles.values() if a.status == 'published']
        articles.sort(key=lambda x: x.views, reverse=True)
        return [a.dict() for a in articles[:limit]]
    
    def get_articles_by_category(self, category: str) -> List[Dict]:
        \"\"\"Lấy bài viết theo danh mục\"\"\"
        return [a.dict() for a in self._articles.values() if a.category == category and a.status == 'published']
    
    def get_articles_by_tag(self, tag: str) -> List[Dict]:
        \"\"\"Lấy bài viết theo tag\"\"\"
        return [a.dict() for a in self._articles.values() if tag in a.tags and a.status == 'published']
    
    def search_articles(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm bài viết\"\"\"
        results = []
        query = query.lower()
        
        for article in self._articles.values():
            if article.status != 'published':
                continue
            
            if (query in article.title.lower() or 
                query in article.content.lower() or 
                query in article.summary.lower() or
                any(query in tag.lower() for tag in article.tags)):
                results.append(article.dict())
        
        return results
