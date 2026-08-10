# ============================================================
# 49_IDCS - Industry Document Classification System Service
# Subsystems: 49.1_DTE (Document Taxonomy Engine)
#             49.2_DCI (Document Category Intelligence)
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


# ============================================================
# 49.1_DTE - Document Taxonomy Engine
# ============================================================
class DocumentTaxonomy:
    """Subsystem DTE: quản lý taxonomy/phân loại tài liệu."""

    def __init__(self):
        self._taxonomies: Dict[str, Dict[str, Any]] = {}
        self._classifications: List[Dict[str, Any]] = []

    def define_taxonomy(self, taxonomy_id: str, name: str,
                        categories: List[str]) -> bool:
        """Định nghĩa cây taxonomy."""
        self._taxonomies[taxonomy_id] = {
            "taxonomy_id": taxonomy_id,
            "name": name,
            "categories": categories,
            "created_at": datetime.now().isoformat(),
        }
        return True

    def classify(self, doc_id: str, content: str, taxonomy_id: str) -> Dict[str, Any]:
        """Phân loại tài liệu."""
        taxonomy = self._taxonomies.get(taxonomy_id, {"categories": ["general"]})
        # Simple keyword-based classification
        category = "general"
        for cat in taxonomy["categories"]:
            if cat.lower() in content.lower():
                category = cat
                break
        result = {
            "classification_id": str(uuid.uuid4())[:12],
            "doc_id": doc_id,
            "taxonomy_id": taxonomy_id,
            "category": category,
            "confidence": 0.85,
            "timestamp": datetime.now().isoformat(),
        }
        self._classifications.append(result)
        return result

    def get_taxonomies(self) -> List[Dict[str, Any]]:
        """Lấy danh sách taxonomy."""
        return list(self._taxonomies.values())

    def count(self) -> int:
        return len(self._classifications)


# ============================================================
# 49.2_DCI - Document Category Intelligence
# ============================================================
class DocumentCategoryIntelligence:
    """Subsystem DCI: phân tích thông minh theo ngành/lĩnh vực."""

    def __init__(self):
        self._industry_profiles: Dict[str, Dict[str, Any]] = {}

    def define_industry(self, industry_id: str, name: str,
                        keywords: List[str]) -> bool:
        """Định nghĩa hồ sơ ngành."""
        self._industry_profiles[industry_id] = {
            "industry_id": industry_id,
            "name": name,
            "keywords": keywords,
            "created_at": datetime.now().isoformat(),
        }
        return True

    def detect_industry(self, content: str) -> Dict[str, Any]:
        """Phát hiện ngành dựa trên nội dung."""
        best = None
        best_score = 0
        for industry_id, profile in self._industry_profiles.items():
            score = sum(1 for kw in profile["keywords"] if kw.lower() in content.lower())
            if score > best_score:
                best_score = score
                best = profile
        if best:
            return {"industry": best["name"], "confidence": best_score / max(len(best["keywords"]), 1)}
        return {"industry": "unknown", "confidence": 0}

    def count(self) -> int:
        return len(self._industry_profiles)


# ============================================================
# 49_IDCS - Main Service
# ============================================================
class IndustryDocumentClassificationService:
    """Dịch vụ phân loại tài liệu theo ngành (IDCS)."""

    def __init__(self):
        self.taxonomy = DocumentTaxonomy()
        self.category_intelligence = DocumentCategoryIntelligence()

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "IDCS",
            "status": "healthy",
            "taxonomies": len(self.taxonomy.get_taxonomies()),
            "classifications": self.taxonomy.count(),
            "industry_profiles": self.category_intelligence.count(),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "IDCS",
            "timestamp": datetime.now().isoformat(),
        }
