"""Dependencies - Dependency Injection Container cho toàn hệ thống SDA."""

from __future__ import annotations

import inspect
import threading
from enum import Enum
from typing import Any, Callable, Dict, Optional, Type, TypeVar

from core.exceptions import DependencyError

T = TypeVar("T")


class ServiceLifetime(str, Enum):
    """Vòng đời của service."""

    SINGLETON = "singleton"
    SCOPED = "scoped"
    TRANSIENT = "transient"


class ServiceDescriptor:
    """Mô tả một service đã đăng ký."""

    def __init__(
        self,
        service_type: Type[Any],
        factory: Optional[Callable[..., Any]] = None,
        lifetime: ServiceLifetime = ServiceLifetime.SINGLETON,
    ) -> None:
        self.service_type = service_type
        self.factory = factory
        self.lifetime = lifetime
        self.instance: Optional[Any] = None


class Container:
    """Dependency Injection Container.

    Quản lý đăng ký, giải quyết và vòng đời của các service.
    """

    def __init__(self) -> None:
        self._registry: Dict[Type[Any], ServiceDescriptor] = {}
        self._lock = threading.RLock()

    def register(
        self,
        service_type: Type[Any],
        factory: Optional[Callable[..., Any]] = None,
        lifetime: ServiceLifetime = ServiceLifetime.SINGLETON,
    ) -> None:
        """Đăng ký một service với vòng đời xác định."""
        with self._lock:
            self._registry[service_type] = ServiceDescriptor(
                service_type=service_type,
                factory=factory,
                lifetime=lifetime,
            )

    def register_instance(self, service_type: Type[Any], instance: Any) -> None:
        """Đăng ký một instance có sẵn (singleton)."""
        with self._lock:
            descriptor = ServiceDescriptor(
                service_type=service_type, lifetime=ServiceLifetime.SINGLETON
            )
            descriptor.instance = instance
            self._registry[service_type] = descriptor

    def resolve(self, service_type: Type[T]) -> T:
        """Giải quyết (khởi tạo/trả về) một service."""
        descriptor = self._registry.get(service_type)
        if descriptor is None:
            raise DependencyError(f"Service {service_type.__name__} is not registered")

        with self._lock:
            if descriptor.lifetime == ServiceLifetime.SINGLETON:
                if descriptor.instance is None:
                    descriptor.instance = self._create_instance(descriptor)
                return descriptor.instance  # type: ignore[return-value]

            if descriptor.lifetime == ServiceLifetime.SCOPED:
                # Với scoped, trả về instance mới cho mỗi scope request (đơn giản ở đây)
                return self._create_instance(descriptor)  # type: ignore[return-value]

            # transient
            return self._create_instance(descriptor)  # type: ignore[return-value]

    def _create_instance(self, descriptor: ServiceDescriptor) -> Any:
        """Tạo instance của service, tự động inject dependency."""
        if descriptor.factory is not None:
            # Factory: inject các service được khai báo là tham số
            params = self._resolve_factory_params(descriptor.factory)
            return descriptor.factory(**params)

        cls = descriptor.service_type
        constructor = cls.__init__
        signature = inspect.signature(constructor)
        kwargs: Dict[str, Any] = {}
        for name, param in signature.parameters.items():
            if name == "self":
                continue
            if param.annotation is inspect.Parameter.empty:
                continue
            param_type = param.annotation
            # Bỏ qua Optional typing (Union)
            origin = getattr(param_type, "__origin__", None)
            if origin is not None:
                continue
            declared = self._registry.get(param_type)
            if declared is not None:
                kwargs[name] = self.resolve(param_type)
        return cls(**kwargs)

    def _resolve_factory_params(self, factory: Callable[..., Any]) -> Dict[str, Any]:
        kwargs: Dict[str, Any] = {}
        signature = inspect.signature(factory)
        for name, param in signature.parameters.items():
            if param.annotation is inspect.Parameter.empty:
                continue
            param_type = param.annotation
            origin = getattr(param_type, "__origin__", None)
            if origin is not None:
                continue
            if param_type in self._registry:
                kwargs[name] = self.resolve(param_type)
        return kwargs

    def has(self, service_type: Type[Any]) -> bool:
        """Kiểm tra service đã được đăng ký chưa."""
        return service_type in self._registry

    def clear(self) -> None:
        """Xóa toàn bộ đăng ký."""
        with self._lock:
            self._registry.clear()


# Container toàn cục (singleton) cho hệ thống
container: Container = Container()

