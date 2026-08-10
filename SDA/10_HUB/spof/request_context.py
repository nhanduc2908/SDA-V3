"""
REQUEST CONTEXT - Ngữ cảnh yêu cầu SPOF

Gói thông tin ngữ cảnh của một yêu cầu/event đi qua SPOF:
- nguồn (source system)
- loại yêu cầu / event type
- payload
- actor (user/role)
- tham chiếu workflow
- metadata / trace
"""

from __future__ import annotations

import uuid
from typing import Dict, Any, Optional
from datetime import datetime


class RequestContext:
    """Ngữ cảnh một yêu cầu/event trong SPOF."""

    def __init__(
        self,
        source: str,
        action: str,
        payload: Optional[Dict[str, Any]] = None,
        actor: Optional[Dict[str, Any]] = None,
        request_id: Optional[str] = None,
        workflow_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        self.request_id = request_id or str(uuid.uuid4())[:8]
        self.source = source
        self.action = action
        self.payload = payload or {}
        self.actor = actor or {}
        self.workflow_id = workflow_id
        self.metadata = metadata or {}
        self.created_at = datetime.now().isoformat()

    def get(self, key: str, default: Any = None) -> Any:
        """Lấy giá trị từ payload."""
        return self.payload.get(key, default)

    def actor_role(self) -> str:
        """Role của actor thực hiện."""
        return self.actor.get("role", "system")

    def actor_id(self) -> str:
        """ID actor."""
        return self.actor.get("id", "system")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "request_id": self.request_id,
            "source": self.source,
            "action": self.action,
            "payload": self.payload,
            "actor": self.actor,
            "workflow_id": self.workflow_id,
            "metadata": self.metadata,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "RequestContext":
        return cls(
            source=data.get("source", ""),
            action=data.get("action", ""),
            payload=data.get("payload", {}),
            actor=data.get("actor", {}),
            request_id=data.get("request_id"),
            workflow_id=data.get("workflow_id"),
            metadata=data.get("metadata", {}),
        )

    def summary(self) -> str:
        return f"[{self.request_id}] {self.source} :: {self.action}"
