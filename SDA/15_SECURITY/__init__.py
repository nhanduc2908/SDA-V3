"""Security System public API.

Exports are loaded lazily so optional crypto/MFA dependencies do not prevent
the stdlib-only token, password, and policy components from being imported.
"""

from __future__ import annotations

from importlib import import_module
from typing import Dict, Tuple


_EXPORTS: Dict[str, Tuple[str, str]] = {
    "SecurityManager": ("security_manager", "SecurityManager"),
    "Encryption": ("encryption", "Encryption"),
    "Hashing": ("hashing", "Hashing"),
    "MFAManager": ("mfa_manager", "MFAManager"),
    "TokenManager": ("token_manager", "TokenManager"),
    "TokenConfigurationError": ("token_manager", "TokenConfigurationError"),
    "PasswordManager": ("password_manager", "PasswordManager"),
    "KeyManager": ("key_manager", "KeyManager"),
    "SecureStorage": ("secure_storage", "SecureStorage"),
}

__all__ = list(_EXPORTS)


def __getattr__(name: str):
    target = _EXPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attribute_name = target
    value = getattr(import_module(f"{__name__}.{module_name}"), attribute_name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))

