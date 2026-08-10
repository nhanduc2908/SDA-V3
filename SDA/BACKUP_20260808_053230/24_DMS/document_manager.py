\"\"\"
DOCUMENT MANAGER - Quan ly tai lieu
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import uuid
from datetime import datetime


class DocumentManager:
    \"\"\"Quản lý tài liệu\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._documents = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("DocumentManager initialized")
        return True
    
    def create_document(self, data: Dict) -> Dict:
        \"\"\"Tạo tài liệu mới\"\"\"
        from .models.document import Document
        
        doc_id = data.get('id') or str(uuid.uuid4())[:8]
        
        document = Document(
            id=doc_id,
            name=data.get('name', 'Untitled'),
            title=data.get('title', 'Untitled'),
            description=data.get('description'),
            filename=data.get('filename', ''),
            file_size=data.get('file_size', 0),
            file_type=data.get('file_type', ''),
            mime_type=data.get('mime_type', 'application/octet-stream'),
            extension=data.get('extension', ''),
            content=data.get('content'),
            created_by=data.get('created_by', 'system'),
            folder_id=data.get('folder_id'),
            tags=data.get('tags', []),
            categories=data.get('categories', []),
            metadata=data.get('metadata', {})
        )
        
        self._documents[doc_id] = document
        self.logger.info(f"Document created: {doc_id}")
        
        return document.dict()
    
    def get_document(self, doc_id: str) -> Optional[Dict]:
        \"\"\"Lấy tài liệu\"\"\"
        doc = self._documents.get(doc_id)
        return doc.dict() if doc else None
    
    def get_all_documents(self) -> List[Dict]:
        \"\"\"Lấy tất cả tài liệu\"\"\"
        return [d.dict() for d in self._documents.values()]
    
    def update_document(self, doc_id: str, data: Dict) -> Optional[Dict]:
        \"\"\"Cập nhật tài liệu\"\"\"
        if doc_id not in self._documents:
            return None
        
        doc = self._documents[doc_id]
        for key, value in data.items():
            if hasattr(doc, key):
                setattr(doc, key, value)
        
        doc.updated_at = datetime.now()
        self.logger.info(f"Document updated: {doc_id}")
        return doc.dict()
    
    def delete_document(self, doc_id: str) -> bool:
        \"\"\"Xóa tài liệu\"\"\"
        if doc_id in self._documents:
            del self._documents[doc_id]
            self.logger.info(f"Document deleted: {doc_id}")
            return True
        return False
    
    def search_documents(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm tài liệu\"\"\"
        results = []
        query = query.lower()
        
        for doc in self._documents.values():
            if (query in doc.name.lower() or 
                query in doc.title.lower() or 
                (doc.description and query in doc.description.lower())):
                results.append(doc.dict())
        
        return results
    
    def get_documents_by_folder(self, folder_id: str) -> List[Dict]:
        \"\"\"Lấy tài liệu theo thư mục\"\"\"
        return [d.dict() for d in self._documents.values() if d.folder_id == folder_id]
