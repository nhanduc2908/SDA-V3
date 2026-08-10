"""
DISCOVERY SERVICE - Dịch vụ phát hiện hệ thống cho SDA

Kết hợp scanner + manifest generator + dependency checker để:
1. Quét manifest.json trên đĩa
2. Sinh contract fallback từ systems_config khi được cung cấp
3. Merge theo id; manifest trên đĩa ghi đè fallback tương ứng
4. Validate contract
5. Kiểm tra dependency
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract
from ..contracts.manifest_generator import ManifestGenerator
from .scanner import DiscoveryScanner
from .dependency_checker import DependencyChecker


class DiscoveryService:
    """Dịch vụ phát hiện hệ thống."""

    def __init__(self, root: Optional[Path] = None):
        self.logger = logging.getLogger(__name__)
        self.root = root
        self.scanner = DiscoveryScanner(root)
        self.generator = ManifestGenerator()
        self.dependency_checker = DependencyChecker()

    def discover(self, fallback_systems: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        """Phát hiện hệ thống và merge manifest với catalog fallback.

        Catalog bảo đảm các hệ thống cũ luôn hiện diện; manifest trên đĩa là
        nguồn chi tiết hơn và được quyền ghi đè contract có cùng ``id``.
        """
        manifest_contracts = self.scanner.discover(self.root)
        fallback_contracts: List[SystemContract] = []
        for sys_data in fallback_systems or []:
            manifest = self.generator.from_system_data(sys_data)
            fallback_contracts.append(SystemContract.from_dict(manifest))

        by_id: Dict[str, SystemContract] = {
            contract.id: contract for contract in fallback_contracts if contract.id
        }
        for contract in manifest_contracts:
            if contract.id:
                by_id[contract.id] = contract
        discovered = list(by_id.values())
        used_fallback = bool(fallback_contracts)

        # Kiểm tra dependency
        dep_report = self.dependency_checker.check(discovered)

        return {
            "total_discovered": len(discovered),
            "used_fallback": used_fallback,
            "source": (
                "merged" if manifest_contracts and fallback_contracts
                else "manifest" if manifest_contracts
                else "config_fallback" if fallback_contracts
                else "empty"
            ),
            "systems": [c.to_dict() for c in discovered],
            "contracts": discovered,
            "dependency_check": dep_report,
            "timestamp": datetime.now().isoformat(),
        }
