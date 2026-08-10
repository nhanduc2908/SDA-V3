"""Ví dụ sử dụng Core System - minh họa cách dùng các thành phần của Core."""

from __future__ import annotations

import asyncio
from typing import Any, Dict, List, Optional

# Import từ Core System
from core.base_controller import BaseController
from core.base_repository import BaseRepository
from core.base_service import BaseService
from core.bootstrap import build_app
from core.dependencies import ServiceLifetime, container
from core.event_bus import EventBusSingleton
from core.exceptions import NotFoundError, ValidationError


# =====================================================================
# 1. Ví dụ: Service quản lý người dùng (dùng BaseService)
# =====================================================================
class User:
    """Domain model đơn giản."""

    def __init__(self, user_id: str, username: str, email: str) -> None:
        self.id = user_id
        self.username = username
        self.email = email

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
        }


class UserRepository(BaseRepository[User]):
    """Repository giả lập cho User (dùng dict trong bộ nhớ)."""

    def __init__(self) -> None:
        super().__init__()
        self._store: Dict[str, User] = {}

    async def create(self, data: Dict[str, Any]) -> User:
        user = User(
            user_id=data["id"],
            username=data["username"],
            email=data["email"],
        )
        self._store[user.id] = user
        self.logger.info("Created user: %s", user.username)
        return user

    async def get(self, obj_id: str) -> Optional[User]:
        return self._store.get(obj_id)

    async def list(
        self,
        filters: Optional[Dict[str, Any]] = None,
        page: int = 1,
        page_size: int = 100,
    ) -> List[User]:
        return list(self._store.values())

    async def update(self, obj_id: str, data: Dict[str, Any]) -> Optional[User]:
        user = self._store.get(obj_id)
        if not user:
            return None
        if "username" in data:
            user.username = data["username"]
        if "email" in data:
            user.email = data["email"]
        return user

    async def delete(self, obj_id: str) -> bool:
        return self._store.pop(obj_id, None) is not None

    async def count(self, filters: Optional[Dict[str, Any]] = None) -> int:
        return len(self._store)


class UserService(BaseService[User]):
    """Service quản lý người dùng."""

    _service_name = "user_service"

    def __init__(self, repository: UserRepository) -> None:
        super().__init__()
        self._repository = repository

    async def create_user(self, data: Dict[str, Any]) -> User:
        # Validation
        self.validate_required(data, ["id", "username", "email"])
        if "@" not in data["email"]:
            raise ValidationError("Invalid email", details={"email": data["email"]})

        user = await self._repository.create(data)
        # Phát sự kiện
        self.emit("user.created", {"id": user.id, "username": user.username})
        return user

    async def get_user(self, user_id: str) -> Optional[User]:
        user = await self._repository.get(user_id)
        if not user:
            raise NotFoundError("User not found", details={"id": user_id})
        return user


# =====================================================================
# 2. Ví dụ: Controller FastAPI (dùng BaseController)
# =====================================================================
class UserController(BaseController):
    """Controller cho User."""

    _prefix = "/api/v1/users"
    _tags = ["users"]

    def __init__(self, service: UserService) -> None:
        self._service = service
        super().__init__()

    def _register_routes(self) -> None:
        from fastapi import Body, HTTPException

        @self.router.get("/{user_id}")
        async def get_user(user_id: str) -> Dict[str, Any]:
            try:
                user = await self._service.get_user(user_id)
                return self.ok(user.to_dict() if user else None)
            except NotFoundError as exc:
                raise HTTPException(status_code=404, detail=exc.to_dict())

        @self.router.post("")
        async def create_user(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
            try:
                user = await self._service.create_user(payload)
                return self.created(user.to_dict())
            except ValidationError as exc:
                raise HTTPException(status_code=400, detail=exc.to_dict())


# =====================================================================
# 3. Ví dụ: Event bus
# =====================================================================
def on_user_created(data: Dict[str, Any]) -> None:
    """Handler đồng bộ lắng nghe sự kiện user.created."""
    print(f"[EVENT] User created: {data['username']}")


async def on_user_created_async(data: Dict[str, Any]) -> None:
    """Handler bất đồng bộ."""
    print(f"[EVENT ASYNC] User created async: {data['username']}")


# =====================================================================
# 4. Ví dụ: Dependency Injection
# =====================================================================
def setup_di() -> None:
    """Đăng ký các service vào container."""
    container.register(UserRepository, lifetime=ServiceLifetime.SINGLETON)
    # UserService phụ thuộc UserRepository - sẽ tự inject
    container.register(UserService, lifetime=ServiceLifetime.SINGLETON)


# =====================================================================
# 5. Ví dụ: Chạy chính
# =====================================================================
async def main() -> None:
    print("=" * 60)
    print("SDA CORE SYSTEM - EXAMPLE")
    print("=" * 60)

    # Khởi tạo ứng dụng
    app = build_app()
    print(f"\n[1] App built: {app.config.app_name} v{app.config.version}")
    print(f"    Environment: {app.config.environment.value}")

    # Container
    setup_di()
    service = container.resolve(UserService)
    print("[2] Dependency injection resolved UserService")

    # Event bus
    bus = EventBusSingleton.instance()
    bus.subscribe("user.created", on_user_created)
    bus.subscribe("user.created", on_user_created_async)
    print("[3] Event bus subscribed")

    # Sử dụng service
    user = await service.create_user(
        {"id": "u1", "username": "alice", "email": "alice@example.com"}
    )
    fetched = await service.get_user("u1")
    if fetched is not None:
        print(f"[4] Created & fetched user: {fetched.username} ({fetched.email})")

    # Lỗi validation
    try:
        await service.create_user({"id": "u2", "username": "bob", "email": "bademail"})
    except ValidationError as exc:
        print(f"[5] Validation error captured: {exc.error_code}")

    # Lỗi not found
    try:
        await service.get_user("nonexistent")
    except NotFoundError as exc:
        print(f"[6] Not found error captured: {exc.error_code}")

    # Lifecycle
    app.start()
    print(f"[7] App running: {app.is_running()}")
    app.shutdown()
    print(f"[8] App stopped, lifecycle state: {app.lifecycle.state}")

    print("\n" + "=" * 60)
    print("CORE SYSTEM EXAMPLE COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
