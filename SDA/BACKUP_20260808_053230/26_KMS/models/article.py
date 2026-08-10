\"\"\"
ARTICLE MODEL - Model bai viet tri thuc
\"\"\"

from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field


class Article(BaseModel):
    \"\"\"Model bài viết\"\"\"
    
    id: Optional[str] = None
    title: str
    slug: str
    content: str
    summary: Optional[str] = None
    
    # Metadata
    author: str
    author_id: Optional[str] = None
    category: str
    tags: List[str] = Field(default_factory=list)
    
    # Status
    status: str = "draft"  # draft, pending_review, published, archived
    is_featured: bool = False
    is_pinned: bool = False
    
    # Statistics
    views: int = 0
    likes: int = 0
    shares: int = 0
    comments: int = 0
    
    # Version
    version: str = "1.0"
    version_history: List[Dict] = Field(default_factory=list)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    published_at: Optional[datetime] = None
    
    # SEO
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    seo_keywords: List[str] = Field(default_factory=list)
    
    # Permissions
    is_public: bool = True
    allowed_roles: List[str] = Field(default_factory=list)
    
    # Related
    related_articles: List[str] = Field(default_factory=list)
    references: List[Dict] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Introduction to SDA System",
                "slug": "introduction-to-sda-system",
                "content": "SDA System is a platform for...",
                "author": "admin",
                "category": "getting_started",
                "tags": ["sda", "introduction", "tutorial"],
                "status": "published"
            }
        }
