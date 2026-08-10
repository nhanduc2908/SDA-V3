# 📋 TODO — TRIỂN KHAI SDA HMPC ARCHITECTURE
# SDA Hybrid Modular Plugin Control-Plane Architecture

> Mục tiêu: Xây dựng HUB Control Plane trong 10_HUB + Dynamic Sidebar trong GUI,
> giữ nguyên 43 hệ thống độc lập, không viết lại toàn bộ.

## Giai đoạn 1: Contracts (System Contract)
- [x] Tạo `10_HUB/contracts/__init__.py`
- [x] Tạo `10_HUB/contracts/system_contract.py` — model SystemContract
- [x] Tạo `10_HUB/contracts/validator.py` — validate manifest
- [x] Tạo `10_HUB/contracts/manifest_generator.py` — sinh manifest.json cho 43 hệ thống từ systems_config

## Giai đoạn 2: Registry
- [x] Tạo `10_HUB/registry/__init__.py`
- [x] Tạo `10_HUB/registry/system_registry.py`
- [x] Tạo `10_HUB/registry/navigation_registry.py`
- [x] Tạo `10_HUB/registry/permission_registry.py`
- [x] Tạo `10_HUB/registry/service_registry.py`

## Giai đoạn 3: Discovery + Health
- [x] Tạo `10_HUB/discovery/__init__.py`
- [x] Tạo `10_HUB/discovery/scanner.py` — tìm manifest.json
- [x] Tạo `10_HUB/discovery/dependency_checker.py`
- [x] Tạo `10_HUB/health/__init__.py`
- [x] Tạo `10_HUB/health/health_checker.py`

## Giai đoạn 4: RBAC
- [x] Tạo `10_HUB/rbac/__init__.py`
- [x] Tạo `10_HUB/rbac/role_manager.py`
- [x] Tạo `10_HUB/rbac/authorization.py`

## Giai đoạn 5: Navigation + Lifecycle
- [x] Tạo `10_HUB/navigation/__init__.py`
- [x] Tạo `10_HUB/navigation/menu_builder.py`
- [x] Tạo `10_HUB/navigation/sidebar_builder.py`
- [x] Tạo `10_HUB/navigation/navigation_service.py`
- [x] Tạo `10_HUB/lifecycle/__init__.py`
- [x] Tạo `10_HUB/lifecycle/lifecycle_manager.py`

## Giai đoạn 6: Event Bus + API
- [x] Tạo `10_HUB/events/__init__.py`
- [x] Tạo `10_HUB/events/event_bus.py`
- [x] Tạo `10_HUB/api/__init__.py`
- [x] Tạo `10_HUB/api/systems.py`, `navigation.py`, `health.py`, `events.py`, `hub.py`

## Giai đoạn 7: Control Plane Facade
- [x] Tạo `10_HUB/control_plane.py` — facade điều phối toàn bộ
- [x] Sửa `10_HUB/__init__.py` — sửa import sai, export ControlPlane

## Giai đoạn 8: GUI Dynamic Sidebar
- [x] Tạo `gui/dynamic_sidebar.py` — sidebar sinh từ HUB navigation
- [x] Cập nhật `gui/main_window.py` — dùng dynamic sidebar (sửa indent + thêm handlers)
- [x] Cập nhật `gui/system_integration.py` — dùng ControlPlane (sửa indent _init_hub)

## Giai đoạn 9: Kiểm thử
- [x] Tạo `test_hub_control_plane.py` — verify discovery/registry/rbac/navigation
- [x] Chạy kiểm thử, xác nhận 43 systems + HUB hoạt động (43 discovery, 43 registry, dependency ok, RBAC ok)
