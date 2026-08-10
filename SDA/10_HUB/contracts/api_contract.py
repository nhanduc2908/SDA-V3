"""
API CONTRACT - Hợp đồng API cho các hệ thống SDA

Định nghĩa chuẩn endpoint/action mà một hệ thống phải cung cấp
để HUB Gateway và các client (GUI/WUI/Dashboard/Mobile) gọi được
một cách thống nhất.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict


@dataclass
class APIEndpoint:
    """Một endpoint API của hệ thống."""
    path: str = ""
    method: str = "GET"          # GET/POST/PUT/PATCH/DELETE
    description: str = ""
    auth: bool = True
    permissions: List[str] = field(default_factory=list)
    request_schema: Dict[str, Any] = field(default_factory=dict)
    response_schema: Dict[str, Any] = field(default_factory=dict)


@dataclass
class APIContract:
    """Hợp đồng API của một hệ thống SDA."""
    base_path: str = ""
    version: str = "v1"
    endpoints: List[APIEndpoint] = field(default_factory=list)
    rate_limit: Optional[int] = None
    timeout: int = 30

    def add_endpoint(self, path: str, method: str = "GET",
                     description: str = "", permissions: List[str] = None) -> None:
        self.endpoints.append(APIEndpoint(
            path=path, method=method, description=description,
            permissions=permissions or [],
        ))

    def get_endpoint(self, path: str, method: str = "GET") -> Optional[APIEndpoint]:
        for ep in self.endpoints:
            if ep.path == path and ep.method == method:
                return ep
        return None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "APIContract":
        endpoints = [
            APIEndpoint(**ep) if isinstance(ep, dict) else ep
            for ep in data.get("endpoints", [])
        ]
        return cls(
            base_path=data.get("base_path", ""),
            version=data.get("version", "v1"),
            endpoints=endpoints,
            rate_limit=data.get("rate_limit"),
            timeout=data.get("timeout", 30),
        )

    def summary(self) -> Dict[str, Any]:
        return {
            "base_path": self.base_path,
            "version": self.version,
            "endpoints": len(self.endpoints),
            "methods": sorted({ep.method for ep in self.endpoints}),
        }
