# ============================================================
# config_generator.py - TỰ ĐỘNG TẠO FILE CẤU HÌNH KHI THIẾU
# Đảm bảo hệ thống luôn có đủ file để chạy
# ============================================================

import hashlib
import json
from pathlib import Path


def _hash_password(password: str) -> str:
    """Băm mật khẩu bằng SHA-256 (khớp với login_window.py)."""
    return hashlib.sha256(password.encode()).hexdigest()


# Băm chuẩn: demo123 / admin123
DEMO_HASH = _hash_password("demo123")
ADMIN_HASH = _hash_password("admin123")


ROLE_CONFIG = {
    "super_admin":       {"level": 10, "icon": "👑", "color": "#ff6b6b", "name": "Super Admin"},
    "system_admin":      {"level": 9,  "icon": "⚙️", "color": "#64ffda", "name": "System Admin"},
    "security_admin":    {"level": 8,  "icon": "🔒", "color": "#ffd93d", "name": "Security Admin"},
    "dba":               {"level": 7,  "icon": "🗄️", "color": "#a29bfe", "name": "DBA"},
    "operations_manager":{"level": 6,  "icon": "📊", "color": "#fd79a8", "name": "Ops Manager"},
    "team_leader":       {"level": 5,  "icon": "👥", "color": "#00cec9", "name": "Team Leader"},
    "analyst":           {"level": 4,  "icon": "📈", "color": "#fdcb6e", "name": "Analyst"},
    "operator":          {"level": 3,  "icon": "🖥️", "color": "#00b894", "name": "Operator"},
    "user":              {"level": 2,  "icon": "👤", "color": "#74b9ff", "name": "User"},
    "guest":             {"level": 1,  "icon": "👋", "color": "#dfe6e9", "name": "Guest"},
}


def default_users() -> dict:
    """Tạo users.json mặc định với 10 role (20 tài khoản, demo + thật)."""
    users = {}
    for role, cfg in ROLE_CONFIG.items():
        # Tài khoản thật
        users[role] = {
            "level": cfg["level"],
            "fullname": cfg["name"],
            "color": cfg["color"],
            "is_demo": False,
            "permissions": [],
            "password": ADMIN_HASH,
            "icon": cfg["icon"],
            "role": role,
            "last_login": None,
            "active": True,
            "created": "",
            "email": f"{role}@sda.com",
        }
        # Tài khoản demo
        users[f"demo_{role}"] = {
            "level": cfg["level"],
            "fullname": f"Demo {cfg['name']}",
            "color": cfg["color"],
            "is_demo": True,
            "permissions": [],
            "password": DEMO_HASH,
            "icon": cfg["icon"],
            "role": role,
            "last_login": None,
            "active": True,
            "created": "",
            "email": f"demo_{role}@sda.com",
        }
    return users


def default_config() -> dict:
    """Tạo config.json mặc định."""
    return {
        "app": {
            "name": "SDA",
            "version": "3.0.0",
            "debug": True,
            "environment": "development",
        },
        "database": {
            "host": "localhost",
            "port": 3306,
            "name": "sda_db",
            "user": "root",
            "password": "",
        },
        "api": {
            "host": "0.0.0.0",
            "port": 8000,
            "prefix": "/api/v1",
        },
        "logging": {
            "level": "INFO",
            "file": "logs/sda.log",
            "max_size": 10485760,
            "backup_count": 5,
        },
        "ai": {
            "enabled": True,
            "source": "sdais",
            "fallback": "builtin",
            "text_analysis": True,
            "data_analysis": True,
            "system_health": True,
            "assistant": True,
        },
        "upload": {
            "dir": "uploads",
            "max_size": 104857600,
            "allowed_extensions": [".txt", ".pdf", ".docx", ".xlsx", ".csv", ".json"],
        },
    }


class ConfigGenerator:
    """Tự động tạo các file cấu hình còn thiếu."""

    def __init__(self, root: Path):
        self.root = Path(root)

    def _path(self, relative: str) -> Path:
        return self.root / relative

    def _write_json(self, relative: str, data) -> Path:
        path = self._path(relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return path

    def ensure_users_json(self, force=False) -> bool:
        """Tạo users.json nếu thiếu. Trả về True nếu tạo mới."""
        path = self._path("users.json")
        if path.exists() and not force:
            return False
        self._write_json("users.json", default_users())
        return True

    def ensure_config_json(self, force=False) -> bool:
        """Tạo config.json nếu thiếu. Trả về True nếu tạo mới."""
        path = self._path("config.json")
        if path.exists() and not force:
            return False
        self._write_json("config.json", default_config())
        return True

    def ensure_logs_dir(self) -> bool:
        """Tạo thư mục logs nếu thiếu."""
        path = self._path("logs")
        if path.exists():
            return False
        path.mkdir(parents=True, exist_ok=True)
        return True

    def ensure_all(self, force=False) -> dict:
        """Tạo toàn bộ file cấu hình còn thiếu. Trả về báo cáo."""
        report = {
            "users.json": self.ensure_users_json(force=force),
            "config.json": self.ensure_config_json(force=force),
            "logs_dir": self.ensure_logs_dir(),
        }
        return report


def auto_fix_configs(root: Path) -> dict:
    """Tiện ích nhanh: tạo mọi file cấu hình còn thiếu."""
    return ConfigGenerator(root).ensure_all()
