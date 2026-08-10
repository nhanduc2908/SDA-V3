"""
EVENT CONTRACT - Hợp đồng sự kiện cho các hệ thống SDA

Định nghĩa chuẩn events mà một hệ thống publish/subscribe,
để Event Bus của HUB có thể điều phối bất đồng bộ đồng nhất.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict


@dataclass
class EventSchema:
    """Khai báo một event type."""
    name: str = ""
    description: str = ""
    payload_schema: Dict[str, Any] = field(default_factory=dict)


@dataclass
class EventContract:
    """Hợp đồng sự kiện của một hệ thống SDA."""
    system_id: str = ""
    publish: List[EventSchema] = field(default_factory=list)
    subscribe: List[str] = field(default_factory=list)

    def add_publish(self, name: str, description: str = "",
                    payload_schema: Dict[str, Any] = None) -> None:
        self.publish.append(EventSchema(
            name=name, description=description,
            payload_schema=payload_schema or {},
        ))

    def add_subscribe(self, event_name: str) -> None:
        if event_name not in self.subscribe:
            self.subscribe.append(event_name)

    def get_publish_names(self) -> List[str]:
        return [e.name for e in self.publish]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EventContract":
        publish = [
            EventSchema(**e) if isinstance(e, dict) else e
            for e in data.get("publish", [])
        ]
        return cls(
            system_id=data.get("system_id", ""),
            publish=publish,
            subscribe=data.get("subscribe", []),
        )

    def summary(self) -> Dict[str, Any]:
        return {
            "system_id": self.system_id,
            "publish": self.get_publish_names(),
            "subscribe": self.subscribe,
        }
