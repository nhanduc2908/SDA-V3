# TODO — 06_GUI Desktop Application (Tkinter) + Root Entry Points

Trạng thái thực tế trên đĩa: `06_GUI` là ứng dụng **Tkinter** với cấu trúc
`login/`, `common/`, `dashboards/` (10 role), `connectors/`, `services/`,
`database/`, `resources/`, `tests/`. Root SDA cần entry points trỏ đúng vào
Tkinter app và thêm launcher + shared layer theo phương án tổng hợp.

## Package Foundation (trên đĩa)

- [x] `SDA/06_GUI/main.py` — Tkinter entry point (import `login`, `config`)
- [x] `SDA/06_GUI/config.py` — `APP_CONFIG`
- [x] `SDA/06_GUI/requirements.txt` — tkinter, pillow, sqlite3, ...
- [x] `SDA/06_GUI/login/` — auth_handler, login_window, role_permissions, session_manager

## Common / Widgets (trên đĩa)

- [x] `SDA/06_GUI/common/base_dashboard.py`
- [x] `SDA/06_GUI/common/widgets/status_bar.py`
- [ ] `SDA/06_GUI/common/constants.py` — hằng số dùng chung
- [ ] `SDA/06_GUI/common/utils.py` — hàm tiện ích
- [ ] `SDA/06_GUI/common/styles.py` — style Tkinter

## Login (trên đĩa)

- [x] `SDA/06_GUI/login/auth_handler.py`
- [x] `SDA/06_GUI/login/login_window.py`
- [x] `SDA/06_GUI/login/role_permissions.py`
- [x] `SDA/06_GUI/login/session_manager.py`
- [ ] `SDA/06_GUI/login/password_manager.py` — mã hóa mật khẩu

## Dashboards (10 role — chỉ có dashboard.py)

- [x] `SDA/06_GUI/dashboards/super_admin/dashboard.py`
- [x] ... (9 role còn lại: system_admin, security_admin, dba, operations_manager,
      team_leader, analyst, operator, user, guest)
- [ ] Hoàn thiện sidebar/toolbar/workspace cho mỗi role (nếu cần)

## Connectors (trên đĩa)

- [x] `SDA/06_GUI/connectors/connection_manager.py`
- [x] `SDA/06_GUI/connectors/database_connector.py`
- [x] `SDA/06_GUI/connectors/api_connector.py`
- [x] `SDA/06_GUI/connectors/service_connector.py`
- [x] `SDA/06_GUI/connectors/network_connector.py`

## Database / Services (trên đĩa)

- [x] `SDA/06_GUI/database/__init__.py` + `migrations/`
- [x] `SDA/06_GUI/services/__init__.py`

## Root Entry Points (sửa cho đúng Tkinter)

- [x] `SDA/_boot.py` — `boot_gui` trỏ vào Tkinter app (06_GUI.main)
- [x] `SDA/main.py` — `--cli` truyền đúng args
- [x] `SDA/cli.py` — đọc từ Tkinter (`roles`, `users`, `info`) + UTF-8 stdout
- [x] `SDA/launcher.py` — universal launcher (`gui`, `server`, `cli`, `worker`)
- [x] `SDA/_boot.py` — thêm `boot_worker`

## Shared Layer (mới)

- [ ] `SDA/shared/__init__.py`
- [ ] `SDA/shared/business_logic/` — models, services, validators
- [ ] `SDA/shared/data/` — repositories, database
- [ ] `SDA/shared/network/` — api_client
- [ ] `SDA/shared/utils/` — logger, config_loader, security

## Tests

- [x] `SDA/06_GUI/tests/test_auth.py` — xác thực + role_permissions (9 tests)
- [x] `SDA/06_GUI/tests/test_session.py` — session manager (7 tests)
- [x] chạy `pytest` cho phần test không cần GUI — **16 passed**

## Final Verification

- [x] `python main.py` từ root → import OK (Tkinter GUI)
- [x] `python main.py --cli users/roles/info` từ root → CLI hoạt động
- [x] `python launcher.py --info` → thông tin nền tảng
- [x] `python launcher.py --help` → trợ giúp
- [x] `python worker.py` → chạy worker
- [x] `SDA/_boot.py` — expose 5 hàm boot (gui, gui_shell, server, cli, worker)
- [x] Cập nhật `README.md` (kiến trúc hợp nhất + root entry points)
