\"\"\"
KMS MANAGER - Quan ly KMS chinh
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
from ..utils.singleton import Singleton


class KMSManager(metaclass=Singleton):
    \"\"\"Quản lý KMS tập trung\"\"\"
    
    def __init__(self):
        self._initialized = False
        self._articles = {}
        self._categories = {}
        self._tags = {}
        self._experts = {}
        self.logger = logging.getLogger(__name__)
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo KMS Manager\"\"\"
        try:
            from .knowledge_base import KnowledgeBase
            from .article_manager import ArticleManager
            from .category_manager import CategoryManager
            from .tag_manager import TagManager
            
            self.knowledge_base = KnowledgeBase()
            self.article_manager = ArticleManager()
            self.category_manager = CategoryManager()
            self.tag_manager = TagManager()
            
            self.knowledge_base.initialize()
            self.article_manager.initialize()
            self.category_manager.initialize()
            self.tag_manager.initialize()
            
            self._load_default_categories()
            self._load_default_tags()
            self._initialized = True
            self.logger.info("KMS Manager initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to initialize KMS Manager: {e}")
            return False
    
    def _load_default_categories(self):
        \"\"\"Tải danh mục mặc định\"\"\"
        from .models.category import Category
        
        default_categories = [
            Category(
                name="Getting Started",
                slug="getting-started",
                description="Hướng dẫn bắt đầu",
                created_by="system",
                order=1
            ),
            Category(
                name="User Guide",
                slug="user-guide",
                description="Hướng dẫn sử dụng",
                created_by="system",
                order=2
            ),
            Category(
                name="Technical",
                slug="technical",
                description="Kiến thức kỹ thuật",
                created_by="system",
                order=3
            ),
            Category(
                name="FAQ",
                slug="faq",
                description="Câu hỏi thường gặp",
                created_by="system",
                order=4
            ),
            Category(
                name="Best Practices",
                slug="best-practices",
                description="Thực hành tốt nhất",
                created_by="system",
                order=5
            )
        ]
        
        for category in default_categories:
            self._categories[category.id] = category
    
    def _load_default_tags(self):
        \"\"\"Tải tags mặc định\"\"\"
        from .models.tag import Tag
        
        default_tags = [
            Tag(name="SDA", slug="sda", created_by="system"),
            Tag(name="Analytics", slug="analytics", created_by="system"),
            Tag(name="AI", slug="ai", created_by="system"),
            Tag(name="Document", slug="document", created_by="system"),
            Tag(name="Security", slug="security", created_by="system"),
            Tag(name="Tutorial", slug="tutorial", created_by="system")
        ]
        
        for tag in default_tags:
            self._tags[tag.id] = tag
    
    def get_articles(self, status: str = None) -> List[Dict]:
        \"\"\"Lấy danh sách bài viết\"\"\"
        articles = list(self._articles.values())
        if status:
            articles = [a for a in articles if a.status == status]
        return [a.dict() for a in articles]
    
    def get_categories(self) -> List[Dict]:
        \"\"\"Lấy danh sách danh mục\"\"\"
        return [c.dict() for c in self._categories.values()]
    
    def get_tags(self) -> List[Dict]:
        \"\"\"Lấy danh sách tags\"\"\"
        return [t.dict() for t in self._tags.values()]
    
    def get_statistics(self) -> Dict[str, Any]:
        \"\"\"Lấy thống kê\"\"\"
        total_articles = len(self._articles)
        published = len([a for a in self._articles.values() if a.status == 'published'])
        draft = len([a for a in self._articles.values() if a.status == 'draft'])
        
        total_views = sum(a.views for a in self._articles.values())
        total_likes = sum(a.likes for a in self._articles.values())
        
        return {
            'total_articles': total_articles,
            'published': published,
            'draft': draft,
            'total_views': total_views,
            'total_likes': total_likes,
            'total_categories': len(self._categories),
            'total_tags': len(self._tags)
        }
    
    def health_check(self) -> Dict[str, bool]:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'kms_manager': self._initialized,
            'knowledge_base': hasattr(self, 'knowledge_base'),
            'article_manager': hasattr(self, 'article_manager'),
            'category_manager': hasattr(self, 'category_manager'),
            'tag_manager': hasattr(self, 'tag_manager')
        }
