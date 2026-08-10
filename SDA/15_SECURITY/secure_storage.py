"""Encrypted local storage with anchored paths and atomic replacement."""

from __future__ import annotations

import json
import logging
import os
import re
import tempfile
from pathlib import Path
from typing import Any, Dict, Optional


class SecureStorage:
    """Store encrypted JSON records beneath one explicitly anchored directory."""

    _SAFE_KEY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$")

    def __init__(self, root: Optional[Path] = None, *, encryption: Any = None) -> None:
        self.logger = logging.getLogger(__name__)
        configured = root or os.getenv("SDA_SECURE_STORAGE_DIR") or "secure_storage"
        self._storage_dir = Path(configured).expanduser().resolve()
        self._encryption = encryption
        self._initialized = False

    @classmethod
    def _validate_key(cls, key: str) -> str:
        if not isinstance(key, str) or not cls._SAFE_KEY.fullmatch(key):
            raise ValueError(
                "storage key must use only letters, digits, dot, underscore, or hyphen"
            )
        if key in {".", ".."} or ".." in key:
            raise ValueError("storage key cannot contain a parent-directory segment")
        return key

    def _path_for(self, key: str) -> Path:
        safe_key = self._validate_key(key)
        candidate = (self._storage_dir / f"{safe_key}.enc").resolve()
        if candidate.parent != self._storage_dir:
            raise ValueError("storage key escapes the secure storage directory")
        return candidate

    @staticmethod
    def _restrict_file(path: Path) -> None:
        try:
            path.chmod(0o600)
        except OSError:
            # Windows ACLs are outside pathlib's portable surface.  The file is
            # still created beneath the caller-selected private directory.
            pass

    def initialize(self) -> bool:
        try:
            self._storage_dir.mkdir(parents=True, exist_ok=True)
            if self._encryption is None:
                from .encryption import Encryption

                key_file = self._storage_dir.parent / "keys" / "encryption.key"
                self._encryption = Encryption(key_file=key_file)
            if hasattr(self._encryption, "initialize") and not self._encryption.initialize():
                return False
            self._initialized = True
            self.logger.info("SecureStorage initialized: %s", self._storage_dir)
            return True
        except Exception as exc:
            self.logger.error("SecureStorage initialization failed: %s", exc)
            self._initialized = False
            return False

    def _ensure_initialized(self) -> bool:
        return self._initialized or self.initialize()

    def save(self, key: str, data: Dict[str, Any]) -> bool:
        target = self._path_for(key)
        if not isinstance(data, dict):
            raise TypeError("secure storage records must be dictionaries")
        if not self._ensure_initialized():
            return False

        temp_path: Optional[Path] = None
        try:
            json_data = json.dumps(
                data, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            )
            encrypted = self._encryption.encrypt(json_data)
            if not isinstance(encrypted, str) or not encrypted:
                return False

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self._storage_dir,
                prefix=f".{target.stem}.",
                suffix=".tmp",
                delete=False,
            ) as handle:
                temp_path = Path(handle.name)
                handle.write(encrypted)
                handle.flush()
                os.fsync(handle.fileno())
            self._restrict_file(temp_path)
            os.replace(temp_path, target)
            self._restrict_file(target)
            return True
        except Exception as exc:
            self.logger.error("Failed to save secure record %s: %s", key, exc)
            return False
        finally:
            if temp_path is not None and temp_path.exists():
                try:
                    temp_path.unlink()
                except OSError:
                    pass

    def load(self, key: str) -> Optional[Dict[str, Any]]:
        target = self._path_for(key)
        if not self._ensure_initialized() or not target.is_file():
            return None
        try:
            encrypted = target.read_text(encoding="utf-8")
            json_data = self._encryption.decrypt(encrypted)
            if not isinstance(json_data, str):
                return None
            value = json.loads(json_data)
            return value if isinstance(value, dict) else None
        except Exception as exc:
            self.logger.error("Failed to load secure record %s: %s", key, exc)
            return None

    def delete(self, key: str) -> bool:
        target = self._path_for(key)
        try:
            target.unlink()
            return True
        except FileNotFoundError:
            return False
        except OSError as exc:
            self.logger.error("Failed to delete secure record %s: %s", key, exc)
            return False

    def list_keys(self) -> list[str]:
        if not self._ensure_initialized():
            return []
        try:
            return sorted(path.stem for path in self._storage_dir.glob("*.enc") if path.is_file())
        except OSError as exc:
            self.logger.error("Failed to list secure records: %s", exc)
            return []

    def exists(self, key: str) -> bool:
        return self._path_for(key).is_file()

