\"\"\"
CATEGORY MANAGER - Quan ly danh muc
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime
import re


class CategoryManager:
    \"\"\"Quản lý danh mục\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._categories = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_default_categories()
        self._initialized = True
        self.logger.info("CategoryManager initialized")
        return True
    
    def _load_default_categories(self):
        \"\"\"Tải danh mục mặc định\"\"\"
        from .models.category import Category
        
        default_categories = [
            {'name': 'Getting Started', 'slug': 'getting-started', 'order': 1},
            {'name': 'User Guide', 'slug': 'user-guide', 'order': 2},
            {'name': 'Technical', 'slug': 'technical', 'order': 3},
            {'name': 'FAQ', 'slug': 'faq', 'order': 4},
            {'name': 'Best Practices', 'slug': 'best-practices', 'order': 5}
        ]
        
        for cat_data in default_categories:
            cat_id = str(uuid.uuid4())[:8]
            category = Category(
                id=cat_id,
                name=cat_data['name'],
                slug=cat_data['slug'],
                created_by='system',
                order=cat_data['order']
            )
            self._categories[cat_id] = category
    
    def create_category(self, data: Dict) -> Dict:
        \"\"\"Tạo danh mục\"\"\"
        from .models.category import Category
        
        cat_id = str(uuid.uuid4())[:8]
        name = data.get('name', 'New Category')
        slug = data.get('slug') or self._generate_slug(name)
        
        category = Category(
            id=cat_id,
            name=name,
            slug=slug,
            description=data.get('description'),
            parent_id=data.get('parent_id'),
            created_by=data.get('created_by', 'system'),
            is_public=data.get('is_public', True),
            icon=data.get('icon'),
            color=data.get('color'),
            order=data.get('order', 0)
        )
        
        self._categories[cat_id] = category
        self.logger.info(f"Category created: {cat_id}")
        return category.dict()
    
    def _generate_slug(self, name: str) -> str:
        \"\"\"Tạo slug\"\"\"
        slug = name.lower()
        slug = re.sub(r'[^a-z0-9]+', '-', slug)
        return slug.strip('-')
    
    def get_category(self, category_id: str) -> Optional[Dict]:
        \"\"\"Lấy danh mục\"\"\"
        category = self._categories.get(category_id)
        return category.dict() if category else None
    
    def get_category_by_slug(self, slug: str) -> Optional[Dict]:
        \"\"\"Lấy danh mục theo slug\"\"\"
        for category in self._categories.values():
            if category.slug == slug:
                return category.dict()
        return None
    
    def get_all_categories(self) -> List[Dict]:
        \"\"\"Lấy tất cả danh mục\"\"\"
        categories = list(self._categories.values())
        categories.sort(key=lambda x: x.order)
        return [c.dict() for c in categories]
    
    def update_category(self, category_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật danh mục\"\"\"
        if category_id not in self._categories:
            return None
        
        category = self._categories[category_id]
        for key, value in data.items():
            if hasattr(category, key):
                setattr(category, key, value)
        
        category.updated_at = datetime.now()
        self.logger.info(f"Category updated: {category_id}")
        return category.dict()
    
    def delete_category(self, category_id: str) -> bool:
        \"\"\"Xóa danh mục\"\"\"
        if category_id in self._categories:
            del self._categories[category_id]
            self.logger.info(f"Category deleted: {category_id}")
            return True
        return False
    
    def get_subcategories(self, parent_id: str) -> List[Dict]:
        \"\"\"Lấy danh mục con\"\"\"
        return [c.dict() for c in self._categories.values() if c.parent_id == parent_id]
    
    def get_category_hierarchy(self) -> List[Dict]:
        \"\"\"Lấy cấu trúc danh mục\"\"\"
        hierarchy = []
        
        # Lấy danh mục gốc
        root_categories = [c for c in self._categories.values() if not c.parent_id]
        root_categories.sort(key=lambda x: x.order)
        
        for root in root_categories:
            hierarchy.append(self._build_category_tree(root))
        
        return hierarchy
    
    def _build_category_tree(self, category) -> Dict:
        \"\"\"Xây dựng cây danh mục\"\"\"
        node = category.dict()
        children = self.get_subcategories(category.id)
        node['children'] = [self._build_category_tree(c) for c in children]
        return node
