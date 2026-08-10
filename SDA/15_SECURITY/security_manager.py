"""Central coordinator for Security System components."""

from __future__ import annotations

import logging
import threading
from typing import Any, Dict, Optional, Union


class Singleton(type):
    """Small thread-safe singleton metaclass local to this standalone package."""

    _instances: Dict[type, object] = {}
    _lock = threading.RLock()

    def __call__(cls, *args, **kwargs):
        with cls._lock:
            if cls not in cls._instances:
                cls._instances[cls] = super().__call__(*args, **kwargs)
            return cls._instances[cls]


class SecurityManager(metaclass=Singleton):
    """Initialize and expose the security primitives as one fail-closed facade."""

    def __init__(self, *, token_secret: Optional[Union[str, bytes]] = None) -> None:
        if getattr(self, "_constructed", False):
            return
        self._constructed = True
        self._initialized = False
        self._token_secret = token_secret
        self._security_level = "high"
        self._encryption_enabled = True
        self._mfa_enabled = True
        self._audit_enabled = True

        self.encryption = None
        self.hashing = None
        self.mfa_manager = None
        self.token_manager = None
        self.password_manager = None
        self.key_manager = None
        self.logger = logging.getLogger(__name__)

    def initialize(self) -> bool:
        """Initialize every required component or leave the facade unavailable."""
        try:
            from .encryption import Encryption
            from .hashing import Hashing
            from .key_manager import KeyManager
            from .mfa_manager import MFAManager
            from .password_manager import PasswordManager
            from .token_manager import TokenManager

            hashing = Hashing()
            components = {
                "encryption": Encryption(),
                "hashing": hashing,
                "mfa_manager": MFAManager(),
                "token_manager": TokenManager(secret_key=self._token_secret),
                "password_manager": PasswordManager(hasher=hashing),
                "key_manager": KeyManager(),
            }
            for name, component in components.items():
                if hasattr(component, "initialize") and not component.initialize():
                    raise RuntimeError(f"{name} failed to initialize")

            for name, component in components.items():
                setattr(self, name, component)
            self._initialized = True
            self.logger.info("SecurityManager initialized")
            return True
        except Exception as exc:
            self._initialized = False
            self.logger.error("Failed to initialize SecurityManager: %s", exc)
            return False

    def _require_initialized(self) -> None:
        if not self._initialized:
            raise RuntimeError("SecurityManager is not initialized")

    def encrypt_data(self, data: str) -> Optional[str]:
        self._require_initialized()
        if not self._encryption_enabled:
            return data
        return self.encryption.encrypt(data)

    def decrypt_data(self, encrypted_data: str) -> Optional[str]:
        self._require_initialized()
        if not self._encryption_enabled:
            return encrypted_data
        return self.encryption.decrypt(encrypted_data)

    def hash_data(self, data: str) -> str:
        self._require_initialized()
        return self.hashing.hash(data)

    def verify_hash(self, data: str, hash_value: str) -> bool:
        self._require_initialized()
        return self.hashing.verify(data, hash_value)

    def generate_mfa_secret(self, user_id: str) -> Dict[str, str]:
        self._require_initialized()
        return self.mfa_manager.generate_secret(user_id)

    def verify_mfa(self, user_id: str, token: str) -> bool:
        self._require_initialized()
        return self.mfa_manager.verify(user_id, token)

    def generate_token(self, user_id: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        self._require_initialized()
        return self.token_manager.generate(user_id, data)

    def verify_token(self, token: str) -> Optional[Dict]:
        self._require_initialized()
        return self.token_manager.verify(token, expected_type="access")

    def get_status(self) -> Dict[str, Any]:
        return {
            "initialized": self._initialized,
            "security_level": self._security_level,
            "encryption_enabled": self._encryption_enabled,
            "mfa_enabled": self._mfa_enabled,
            "audit_enabled": self._audit_enabled,
        }

    def health_check(self) -> Dict[str, bool]:
        return {
            "security_manager": self._initialized,
            "encryption": self.encryption is not None,
            "hashing": self.hashing is not None,
            "mfa": self.mfa_manager is not None,
            "token": self.token_manager is not None,
            "password": self.password_manager is not None,
            "key": self.key_manager is not None,
        }

