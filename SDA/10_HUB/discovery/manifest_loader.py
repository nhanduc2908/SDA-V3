"""
MANIFEST LOADER - Nạp manifest.json thành SystemContract

Tách riêng logic đọc/parse manifest khỏi quét thư mục để Discovery
có thể tái sử dụng và dependency injection dễ dàng.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional

from ..contracts.system_contract import SystemContract
from ..contracts.validator import ManifestValidator


class ManifestLoader:
    """Nạp và validate manifest.json."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.validator = ManifestValidator()

    def load_file(self, manifest_path: Path) -> Optional[Dict[str, Any]]:
        """Đọc nội dung raw manifest.json."""
        try:
            with open(manifest_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            self.logger.error(f"Lỗi đọc manifest {manifest_path}: {e}")
            return None

    def parse(self, manifest: Dict[str, Any]) -> Optional[SystemContract]:
        """Validate và parse manifest thành SystemContract."""
        report = self.validator.validate(manifest)
        if not report.valid:
            self.logger.warning(
                f"Manifest không hợp lệ: {report.errors} warnings={report.warnings}"
            )
            return None
        try:
            return SystemContract.from_dict(manifest)
        except Exception as e:
            self.logger.error(f"Lỗi parse manifest: {e}")
            return None

    def load_and_parse(self, manifest_path: Path) -> Optional[SystemContract]:
        """Đọc + parse + validate manifest.json thành contract."""
        manifest = self.load_file(manifest_path)
        if manifest is None:
            return None
        return self.parse(manifest)

    def to_manifest_dir(self, contract: SystemContract, target_dir: Path) -> Optional[Path]:
        """Ghi contract thành manifest.json vào thư mục."""
        try:
            target_dir.mkdir(parents=True, exist_ok=True)
            manifest_path = target_dir / "manifest.json"
            with open(manifest_path, "w", encoding="utf-8") as f:
                json.dump(contract.to_dict(), f, ensure_ascii=False, indent=2)
            return manifest_path
        except Exception as e:
            self.logger.error(f"Lỗi ghi manifest {target_dir}: {e}")
            return None
