# ============================================================
# 49_IDCS - Industry Document Classification System
# Category: Document Intelligence
# Subsystems: 49.1_DTE (Document Taxonomy), 49.2_DCI (Category Intelligence)
# ============================================================

from .idcs_service import (
    IndustryDocumentClassificationService,
    DocumentTaxonomy,
    DocumentCategoryIntelligence,
)

__all__ = [
    "IndustryDocumentClassificationService",
    "DocumentTaxonomy",
    "DocumentCategoryIntelligence",
]
