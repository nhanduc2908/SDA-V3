# ============================================================
# 43_DOCS - Documentation System Service
# Tạo, quản lý, tìm kiếm tài liệu kỹ thuật
# ============================================================

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class Document:
    """Model tài liệu."""

    def __init__(self, title: str, content: str, category: str,
                 author: str = "", tags: List[str] = None):
        self.doc_id = str(uuid.uuid4())[:8]
        self.title = title
        self.content = content
        self.category = category  # api / guide / reference / changelog
        self.author = author
        self.tags = tags or []
        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at
        self.version = "1.0.0"


class DocService:
    """Dịch vụ quản lý tài liệu."""

    def __init__(self):
        self.documents: Dict[str, Document] = {}

    def create_document(self, title: str, content: str, category: str = "general",
                        author: str = "", tags: List[str] = None) -> Document:
        """Tạo tài liệu mới."""
        doc = Document(title, content, category, author, tags)
        self.documents[doc.doc_id] = doc
        return doc

    def update_document(self, doc_id: str, content: str = None,
                        title: str = None) -> bool:
        """Cập nhật tài liệu."""
        doc = self.documents.get(doc_id)
        if not doc:
            return False
        if content is not None:
            doc.content = content
        if title is not None:
            doc.title = title
        doc.updated_at = datetime.now().isoformat()
        return True

    def get_document(self, doc_id: str) -> Optional[Document]:
        """Lấy tài liệu theo id."""
        return self.documents.get(doc_id)

    def search(self, query: str, category: str = None) -> List[Document]:
        """Tìm kiếm tài liệu theo từ khóa."""
        query = query.lower()
        results = []
        for doc in self.documents.values():
            if category and doc.category != category:
                continue
            if (query in doc.title.lower() or query in doc.content.lower()
                    or any(query in t.lower() for t in doc.tags)):
                results.append(doc)
        return results

    def list_by_category(self, category: str) -> List[Document]:
        """Lấy tài liệu theo thể loại."""
        return [d for d in self.documents.values() if d.category == category]

    def delete_document(self, doc_id: str) -> bool:
        """Xóa tài liệu."""
        return self.documents.pop(doc_id, None) is not None

    def get_categories(self) -> List[str]:
        """Lấy danh sách thể loại."""
        return sorted(set(d.category for d in self.documents.values()))

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return {
            "total_documents": len(self.documents),
            "categories": len(self.get_categories()),
            "api_docs": len(self.list_by_category("api")),
            "guides": len(self.list_by_category("guide")),
        }
