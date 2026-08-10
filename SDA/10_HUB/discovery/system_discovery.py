"""
SYSTEM DISCOVERY - Dịch vụ phát hiện hệ thống tổng hợp

Cung cấp API cấp cao cho Control Plane để phát hiện hệ thống:
- Quét manifest.json trên đĩa
- Fallback sinh manifest từ systems_config
- Validate contract
- Kiểm tra dependency
- Báo cáo kết quả discovery
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract
from ..contracts.manifest_generator import ManifestGenerator
from ..contracts.validator import ManifestValidator
from .manifest_loader import ManifestLoader
from .scanner import DiscoveryScanner
from .dependency_checker import DependencyChecker


class SystemDiscovery:
    """Dịch vụ phát hiện hệ thống tổng hợp cho HUB."""

    def __init__(self, root: Optional[Path] = None):
        self.logger = logging.getLogger(__name__)
        self.root = root
        self.scanner = DiscoveryScanner(root)
        self.loader = ManifestLoader()
        self.generator = ManifestGenerator()
        self.validator = ManifestValidator()
        self.dependency_checker = DependencyChecker()

    def discover_from_manifests(self) -> List[SystemContract]:
        """Quét và nạp các contract từ manifest.json trên đĩa."""
        contracts = []
        for manifest_path in self.scanner.scan_manifests(self.root):
            contract = self.loader.load_and_parse(manifest_path)
            if contract:
                contracts.append(contract)
        return contracts

    def discover_from_config(self, fallback_systems: List[Dict[str, Any]]) -> List[SystemContract]:
        """Sinh contract từ dữ liệu systems_config (fallback)."""
        contracts = []
        for sys_data in fallback_systems:
            manifest = self.generator.from_system_data(sys_data)
            contract = SystemContract.from_dict(manifest)
            if contract:
                contracts.append(contract)
        return contracts

    def discover(
        self,
        fallback_systems: Optional[List[Dict[str, Any]]] = None,
        prefer_manifests: bool = True,
    ) -> Dict[str, Any]:
        """Phát hiện hệ thống; manifest ghi đè catalog fallback theo id."""
        manifest_contracts = self.discover_from_manifests()
        fallback_contracts = self.discover_from_config(fallback_systems or [])
        by_id: Dict[str, SystemContract] = {
            contract.id: contract for contract in fallback_contracts if contract.id
        }
        for contract in manifest_contracts:
            if contract.id:
                by_id[contract.id] = contract
        contracts = list(by_id.values())
        used_fallback = bool(fallback_contracts)

        # Kiểm tra dependency
        dep_report = self.dependency_checker.check(contracts)

        return {
            "total_discovered": len(contracts),
            "source": (
                "merged" if manifest_contracts and fallback_contracts
                else "manifest" if manifest_contracts
                else "config_fallback" if fallback_contracts
                else "empty"
            ),
            "used_fallback": used_fallback,
            "systems": [c.to_dict() for c in contracts],
            "contracts": contracts,
            "dependency_check": dep_report,
            "timestamp": datetime.now().isoformat(),
        }

    def write_manifests(self, fallback_systems: List[Dict[str, Any]], root: Optional[Path] = None) -> Dict[str, Path]:
        """Sinh và ghi manifest.json cho từng hệ thống."""
        base = root or self.root
        if base is None:
            return {}
        return self.generator.write_manifests(fallback_systems, base)
