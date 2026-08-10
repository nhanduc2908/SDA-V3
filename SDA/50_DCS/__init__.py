# ============================================================
# 50_DCS - Document Similarity & Integrity
# Category: Document Intelligence
# Subsystems: 50.1_DFE (Document Fingerprint), 50.2_SSE (Similarity & Semantic Engine)
# ============================================================

from .dcs_service import (
    DocumentSimilarityService,
    DocumentFingerprint,
    SimilarityEngine,
)

__all__ = [
    "DocumentSimilarityService",
    "DocumentFingerprint",
    "SimilarityEngine",
]
