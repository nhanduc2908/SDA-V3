"""
MANIFEST GENERATOR - Sinh manifest.json cho các hệ thống SDA

Thiết lập System Contract cho các hệ thống SDA (43 + 45-55) từ dữ liệu hiện có
(trong gui/systems_config.py), để Discovery có thể hoạt động ngay
mà không cần viết tay từng file manifest.
"""

from __future__ import annotations

import json
from typing import Dict, Any, List, Optional
from pathlib import Path

from .system_contract import SystemContract


class ManifestGenerator:
    """Sinh manifest cho hệ thống SDA."""

    # Ánh xạ nhóm -> permission prefix
    GROUP_PERMISSION_PREFIX = {
        "core": "CORE",
        "interface": "UI",
        "security": "SEC",
        "data": "DATA",
        "document": "DOC",
        "workflow": "WF",
        "monitoring": "MON",
        "integration": "INT",
        "admin": "ADM",
        "support": "SUP",
        "platform": "PLT",
        "secureops": "SRO",
        "doctintel": "DCI",
        "ctrlops": "CTRL",
        "sva": "SVA",
    }

    def from_system_data(self, sys_data: Dict[str, Any]) -> Dict[str, Any]:
        """Tạo manifest từ một dict hệ thống (systems_config style)."""
        code = sys_data.get("code", "")
        group = sys_data.get("group", "")
        name = sys_data.get("name", "")
        port = sys_data.get("port") or None
        icon = sys_data.get("icon", "📦")
        path = sys_data.get("path", "")
        desc = sys_data.get("desc", "")

        prefix = self.GROUP_PERMISSION_PREFIX.get(group, code.upper() or "SYS")

        return {
            "id": code,
            "name": name,
            "version": "1.0.0",
            "type": "python",
            "status": "active",
            "owner": "SDA",
            "category": group.upper(),
            "description": desc,
            "path": path,
            "group": group,
            "icon": icon,
            "port": port,
            "enabled": True,
            "subsystems": [],
            "apis": [f"/api/{code.lower()}"],
            "runtime": {
                "type": "python",
                "entry": "system.py",
                "port": port,
                # Foundation systems (core) không phụ thuộc chính mình
                "dependencies": [] if group == "core" else ["CORE", "DATABASE"],
            },
            "navigation": {
                "label": name,
                "icon": icon,
                "route": f"/{code.lower()}",
                "parent": group.upper(),
                "order": 999,
            },
            "permissions": [
                f"{prefix}.VIEW",
                f"{prefix}.CREATE",
                f"{prefix}.UPDATE",
                f"{prefix}.DELETE",
            ],
            "health": {
                "endpoint": "/health",
                "interval": 10,
                "timeout": 5,
            },
            "lifecycle": {
                "entry": "system.py",
                "port": port,
            },
            "events": {
                "publish": [f"{code.upper()}_CREATED", f"{code.upper()}_UPDATED"],
                "subscribe": [],
            },
        }

    def generate_for_systems(self, systems: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sinh manifest cho danh sách hệ thống."""
        return [self.from_system_data(s) for s in systems]

    def to_contract(self, manifest: Dict[str, Any]) -> SystemContract:
        """Chuyển manifest thành SystemContract."""
        return SystemContract.from_dict(manifest)

    def write_manifests(self, systems: List[Dict[str, Any]], root: Path) -> Dict[str, Path]:
        """Ghi file manifest.json cho từng hệ thống vào thư mục của nó."""
        written = {}
        for sys_data in systems:
            manifest = self.from_system_data(sys_data)
            code = sys_data.get("code", "")
            path = sys_data.get("path", "")
            target_dir = root / path if path else root / f"{code}"
            try:
                target_dir.mkdir(parents=True, exist_ok=True)
                manifest_path = target_dir / "manifest.json"
                with open(manifest_path, "w", encoding="utf-8") as f:
                    json.dump(manifest, f, ensure_ascii=False, indent=2)
                written[code] = manifest_path
            except Exception:
                continue
        return written