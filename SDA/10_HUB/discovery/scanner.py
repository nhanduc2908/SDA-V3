"""
DISCOVERY SCANNER - Quét hệ thống tìm manifest.json

Tự động phát hiện hệ thống mới (ví dụ 44_AI/) chỉ cần có manifest.json.
Nếu không tìm thấy manifest, dùng ManifestGenerator để sinh contract
từ dữ liệu systems_config khi được cấu hình.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional

from ..contracts.system_contract import SystemContract
from ..contracts.validator import ManifestValidator


class DiscoveryScanner:
    """Quét thư mục tìm manifest.json và parse thành SystemContract."""

    MANIFEST_FILENAME = "manifest.json"

    def __init__(self, root: Optional[Path] = None):
        self.logger = logging.getLogger(__name__)
        self.root = root
        self.validator = ManifestValidator()

    def load_manifest(self, manifest_path: Path) -> Optional[Dict[str, Any]]:
        """Đọc nội dung manifest.json."""
        try:
            with open(manifest_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            self.logger.error(f"Lỗi đọc manifest {manifest_path}: {e}")
            return None

    def scan_manifests(self, root: Optional[Path] = None) -> List[Path]:
        """Quét và trả về danh sách đường dẫn các manifest.json."""
        base = root or self.root
        if base is None or not base.exists():
            return []
        return list(base.rglob(self.MANIFEST_FILENAME))

    def parse_manifest(self, manifest: Dict[str, Any]) -> Optional[SystemContract]:
        """Parse và validate manifest thành contract."""
        report = self.validator.validate(manifest)
        if not report.valid:
            self.logger.warning(f"Manifest không hợp lệ: {report.errors}")
            return None
        return SystemContract.from_dict(manifest)

    def discover(self, root: Optional[Path] = None) -> List[SystemContract]:
        """Quét và trả về tất cả contract phát hiện được."""
        contracts = []
        for manifest_path in self.scan_manifests(root):
            manifest = self.load_manifest(manifest_path)
            if manifest:
                contract = self.parse_manifest(manifest)
                if contract:
                    contracts.append(contract)
        self.logger.info(f"Discovery: tìm thấy {len(contracts)} hệ thống có manifest.")
        return contracts
