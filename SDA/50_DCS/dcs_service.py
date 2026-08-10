# ============================================================
# 50_DCS - Document Similarity & Integrity System Service
# Subsystems: 50.1_DFE (Document Fingerprint Engine)
#             50.2_SSE (Similarity & Semantic Engine)
# ============================================================
from __future__ import annotations

import uuid
import hashlib
from datetime import datetime
from typing import Dict, Any, List, Optional


# ============================================================
# 50.1_DFE - Document Fingerprint Engine
# ============================================================
class DocumentFingerprint:
    """Subsystem DFE: tạo vân tay tài liệu để kiểm tra nguyên gốc."""

    def __init__(self):
        self._fingerprints: Dict[str, Dict[str, Any]] = {}

    def generate_fingerprint(self, doc_id: str, content: str) -> Dict[str, Any]:
        """Tạo vân tay (hash) cho tài liệu."""
        content_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
        fp = {
            "fingerprint_id": str(uuid.uuid4())[:12],
            "doc_id": doc_id,
            "hash": content_hash,
            "length": len(content),
            "created_at": datetime.now().isoformat(),
        }
        self._fingerprints[doc_id] = fp
        return fp

    def verify_integrity(self, doc_id: str, content: str) -> bool:
        """Xác minh tính toàn vẹn (so sánh hash)."""
        fp = self._fingerprints.get(doc_id)
        if not fp:
            return False
        return fp["hash"] == hashlib.sha256(content.encode("utf-8")).hexdigest()

    def count(self) -> int:
        return len(self._fingerprints)


# ============================================================
# 50.2_SSE - Similarity & Semantic Engine
# ============================================================
class SimilarityEngine:
    """Subsystem SSE: phát hiện trùng/tương đồng nội dung."""

    def __init__(self):
        self._documents: Dict[str, str] = {}
        self._comparisons: List[Dict[str, Any]] = []

    def index_document(self, doc_id: str, content: str) -> bool:
        """Lưu chỉ mục tài liệu."""
        self._documents[doc_id] = content
        return True

    def _jaccard_similarity(self, a: str, b: str) -> float:
        """Tính độ tương đồng Jaccard giữa 2 chuỗi."""
        set_a = set(a.lower().split())
        set_b = set(b.lower().split())
        if not set_a or not set_b:
            return 0.0
        intersection = len(set_a & set_b)
        union = len(set_a | set_b)
        return intersection / union if union else 0.0

    def compare(self, doc_a: str, doc_b: str) -> Dict[str, Any]:
        """So sánh 2 tài liệu."""
        content_a = self._documents.get(doc_a, "")
        content_b = self._documents.get(doc_b, "")
        similarity = self._jaccard_similarity(content_a, content_b)
        result = {
            "comparison_id": str(uuid.uuid4())[:12],
            "doc_a": doc_a,
            "doc_b": doc_b,
            "similarity": round(similarity, 4),
            "is_duplicate": similarity > 0.8,
            "timestamp": datetime.now().isoformat(),
        }
        self._comparisons.append(result)
        return result

    def count(self) -> int:
        return len(self._comparisons)


# ============================================================
# 50_DCS - Main Service
# ============================================================
class DocumentSimilarityService:
    """Dịch vụ tương đồng & toàn vẹn tài liệu (DCS)."""

    def __init__(self):
        self.fingerprint_engine = DocumentFingerprint()
        self.similarity_engine = SimilarityEngine()

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "DCS",
            "status": "healthy",
            "fingerprints": self.fingerprint_engine.count(),
            "indexed_documents": len(self.similarity_engine._documents),
            "comparisons": self.similarity_engine.count(),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "DCS",
            "timestamp": datetime.now().isoformat(),
        }
