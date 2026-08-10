# ============================================================
# 51_CMS - Configuration Management System Service
# Quản lý cấu hình, version, feature flags, distribution
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class ConfigItem:
    """Model cấu hình."""

    def __init__(self, key: str, value: Any, scope: str = "global",
                 description: str = ""):
        self.config_id = str(uuid.uuid4())[:12]
        self.key = key
        self.value = value
        self.scope = scope  # global / system / env
        self.description = description
        self.version = 1
        self.updated_at = datetime.now().isoformat()
        self.updated_by = "system"


class FeatureFlag:
    """Model feature flag."""

    def __init__(self, name: str, enabled: bool = False, description: str = ""):
        self.flag_id = str(uuid.uuid4())[:12]
        self.name = name
        self.enabled = enabled
        self.description = description
        self.updated_at = datetime.now().isoformat()


class ConfigurationManagementService:
    """Dịch vụ quản lý cấu hình (CMS)."""

    def __init__(self):
        self._configs: Dict[str, ConfigItem] = {}
        self._flags: Dict[str, FeatureFlag] = {}
        self._config_history: List[Dict[str, Any]] = []

    def set_config(self, key: str, value: Any, scope: str = "global",
                   description: str = "", updated_by: str = "system") -> ConfigItem:
        """Thiết lập cấu hình."""
        item = self._configs.get(key)
        if item:
            # Lưu lịch sử
            self._config_history.append({
                "config_id": item.config_id,
                "key": key,
                "old_value": item.value,
                "new_value": value,
                "version": item.version,
                "updated_by": updated_by,
                "timestamp": datetime.now().isoformat(),
            })
            item.value = value
            item.scope = scope
            item.description = description
            item.version += 1
            item.updated_at = datetime.now().isoformat()
            item.updated_by = updated_by
        else:
            item = ConfigItem(key, value, scope, description)
            item.updated_by = updated_by
            self._configs[key] = item
        return item

    def get_config(self, key: str) -> Optional[ConfigItem]:
        """Lấy cấu hình."""
        return self._configs.get(key)

    def create_flag(self, name: str, enabled: bool = False,
                    description: str = "") -> FeatureFlag:
        """Tạo feature flag."""
        flag = FeatureFlag(name, enabled, description)
        self._flags[name] = flag
        return flag

    def set_flag(self, name: str, enabled: bool) -> bool:
        """Bật/tắt feature flag."""
        flag = self._flags.get(name)
        if flag:
            flag.enabled = enabled
            flag.updated_at = datetime.now().isoformat()
            return True
        return False

    def is_flag_enabled(self, name: str) -> bool:
        """Kiểm tra feature flag."""
        flag = self._flags.get(name)
        return flag.enabled if flag else False

    def get_config_history(self, key: str = None) -> List[Dict[str, Any]]:
        """Lấy lịch sử cấu hình."""
        if key:
            return [h for h in self._config_history if h["key"] == key]
        return self._config_history

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "CMS",
            "status": "healthy",
            "config_items": len(self._configs),
            "feature_flags": len(self._flags),
            "enabled_flags": sum(1 for f in self._flags.values() if f.enabled),
            "config_history_entries": len(self._config_history),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "CMS",
            "timestamp": datetime.now().isoformat(),
        }
