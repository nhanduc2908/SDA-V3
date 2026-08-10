\"\"\"
TAG MANAGER - Quan ly tag
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
import re


class TagManager:
    \"\"\"Quản lý tag\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._tags = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_tags()
        self._initialized = True
        self.logger.info("TagManager initialized")
        return True
    
    def _load_default_tags(self):
        \"\"\"Tải tags mặc định\"\"\"
        from .models.tag import Tag
        
        default_tags = [
            {'name': 'SDA', 'slug': 'sda'},
            {'name': 'Analytics', 'slug': 'analytics'},
            {'name': 'AI', 'slug': 'ai'},
            {'name': 'Document', 'slug': 'document'},
            {'name': 'Security', 'slug': 'security'},
            {'name': 'Tutorial', 'slug': 'tutorial'}
        ]
        
        for tag_data in default_tags:
            tag_id = str(uuid.uuid4())[:8]
            tag = Tag(
                id=tag_id,
                name=tag_data['name'],
                slug=tag_data['slug'],
                created_by='system'
            )
            self._tags[tag_id] = tag
    
    def create_tag(self, data: Dict) -> Dict:
        \"\"\"Tạo tag\"\"\"
        from .models.tag import Tag
        
        tag_id = str(uuid.uuid4())[:8]
        name = data.get('name', 'New Tag')
        slug = data.get('slug') or self._generate_slug(name)
        
        tag = Tag(
            id=tag_id,
            name=name,
            slug=slug,
            description=data.get('description'),
            created_by=data.get('created_by', 'system')
        )
        
        self._tags[tag_id] = tag
        self.logger.info(f"Tag created: {tag_id}")
        return tag.dict()
    
    def _generate_slug(self, name: str) -> str:
        \"\"\"Tạo slug\"\"\"
        slug = name.lower()
        slug = re.sub(r'[^a-z0-9]+', '-', slug)
        return slug.strip('-')
    
    def get_tag(self, tag_id: str) -> Optional[Dict]:
        \"\"\"Lấy tag\"\"\"
        tag = self._tags.get(tag_id)
        return tag.dict() if tag else None
    
    def get_tag_by_slug(self, slug: str) -> Optional[Dict]:
        \"\"\"Lấy tag theo slug\"\"\"
        for tag in self._tags.values():
            if tag.slug == slug:
                return tag.dict()
        return None
    
    def get_all_tags(self) -> List[Dict]:
        \"\"\"Lấy tất cả tags\"\"\"
        tags = list(self._tags.values())
        tags.sort(key=lambda x: x.name)
        return [t.dict() for t in tags]
    
    def update_tag(self, tag_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật tag\"\"\"
        if tag_id not in self._tags:
            return None
        
        tag = self._tags[tag_id]
        for key, value in data.items():
            if hasattr(tag, key):
                setattr(tag, key, value)
        
        self.logger.info(f"Tag updated: {tag_id}")
        return tag.dict()
    
    def delete_tag(self, tag_id: str) -> bool:
        \"\"\"Xóa tag\"\"\"
        if tag_id in self._tags:
            del self._tags[tag_id]
            self.logger.info(f"Tag deleted: {tag_id}")
            return True
        return False
    
    def get_popular_tags(self, limit: int = 10) -> List[Dict]:
        \"\"\"Lấy tags phổ biến\"\"\"
        tags = list(self._tags.values())
        tags.sort(key=lambda x: x.article_count, reverse=True)
        return [t.dict() for t in tags[:limit]]
    
    def increment_article_count(self, tag_name: str):
        \"\"\"Tăng số lượng bài viết\"\"\"
        for tag in self._tags.values():
            if tag.name == tag_name:
                tag.article_count += 1
                break
