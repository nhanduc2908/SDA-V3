# 06_GUI — Desktop Application (PySide6)

> **Mã hệ thống:** GUI
> **Tên đầy đủ:** Desktop Application
> **Phân lớp:** Hệ thống giao diện
> **Công nghệ:** PySide6 (Qt for Python), Python 3.10+

## Vai trò

Ứng dụng desktop đa nền tảng (Windows, macOS, Linux) cho phép người dùng thao
tác với SDA qua một **dashboard hợp nhất** được giới hạn theo vai trò. Kiến
trúc là **43 hệ thống → 1 GUI → 10 Role Dashboard → RBAC → Router**: một shell
duy nhất, nội dung thay đổi theo role và quyền.

- Giao diện native đa nền tảng bằng PySide6/Qt Widgets.
- Đăng nhập JWT qua API Gateway và chuẩn hóa claims `role`/`roles`.
- Role Portal cho 10 vai trò với dashboard, menu và phạm vi hệ thống riêng.
- Sidebar gom nhóm 43 hệ thống (10 nhóm) — không hiển thị 43 mục cùng lúc.
- Dashboard KPI, biểu đồ và trạng thái hệ thống theo đúng phạm vi vai trò.
- Quản lý hệ thống, người dùng, báo cáo, log và cài đặt theo quyền được cấp.
- Chế độ demo offline với đủ 10 tài khoản vai trò.
- QSettings cho API URL, chu kỳ làm mới, theme, ngôn ngữ và remember-me.

## Kiến trúc hợp nhất

```text
06_GUI/
├── main.py                         # Entry point chính
├── requirements.txt
├── gui/
│   ├── app.py                      # Login flow, RoleContext, điều hướng (kế thừa)
│   ├── role_portal.py              # Ma trận 10 role / 43 hệ thống (nguồn RBAC)
│   ├── permissions.py              # RBAC facade trên role_portal
│   ├── session.py                  # Phiên đăng nhập, user/role context
│   ├── router.py                   # Điều hướng view, RBAC-guarded
│   ├── constants.py                # ViewKey, demo users, catalog 44 hệ thống
│   ├── config.py                   # Cấu hình bền vững bằng QSettings
│   ├── theme.py                    # Re-export theme (tương thích)
│   ├── core/                       # Lõi ứng dụng
│   │   ├── event_bus.py            # Bus sự kiện phát/sub
│   │   ├── state_manager.py        # State toàn cục
│   │   ├── service_registry.py     # Đăng ký/truy xuất service
│   │   ├── error_handler.py        # Xử lý lỗi tập trung
│   │   └── application.py          # Vòng đời ứng dụng
│   ├── shell/                      # Khung giao diện chính
│   │   ├── main_window.py          # MainWindowShell (mở rộng app.MainWindow)
│   │   ├── topbar.py               # Thanh trên (search, notif, user)
│   │   ├── sidebar.py              # GroupedSidebar (nhóm 43 hệ thống)
│   │   ├── breadcrumb.py           # Đường dẫn điều hướng
│   │   ├── statusbar.py            # Thanh trạng thái
│   │   ├── notification_center.py  # Trung tâm thông báo
│   │   └── command_palette.py      # Palette điều hướng nhanh (Ctrl+P)
│   ├── dashboards/                 # 10 role dashboard (registry + config)
│   │   ├── registry.py             # Map role → RoleDashboard
│   │   ├── super_admin.py ... guest.py
│   ├── systems/                    # Nhóm 43 hệ thống
│   │   ├── groups.py               # 10 nhóm → 43 mã (sidebar mock)
│   │   └── registry.py             # View chi tiết hệ thống generic
│   ├── services/                   # Lớp dịch vụ
│   │   ├── api_service.py / auth_service.py / database_service.py
│   │   ├── document_service.py / analytics_service.py / notification_service.py
│   ├── themes/                     # colors.py, light.py, dark.py
│   ├── views/                      # Login, Dashboard, Systems, Users, ...
│   ├── widgets/                    # sidebar, statusbar, system_card, charts
│   └── dialogs/                    # about, user
├── tests/
│   ├── test_api_client.py
│   ├── test_role_portal.py
│   ├── test_gui.py
│   ├── test_permissions.py
│   ├── test_session.py
│   └── test_router.py
└── TODO.md
```

## 10 vai trò và tài khoản demo

| Role ID | Tên hiển thị | Username | Password |
|---|---|---|---|
| `SUPER_ADMIN` | Super Administrator | `admin` | `admin123` |
| `SYS_ADMIN` | System Administrator | `sysadmin` | `sysadmin123` |
| `SEC_ADMIN` | Security Administrator | `secadmin` | `secadmin123` |
| `DBA` | Database Administrator | `dba` | `dba123` |
| `OPS_MANAGER` | Operations Manager | `manager` | `manager123` |
| `TEAM_LEADER` | Team Leader | `leader` | `leader123` |
| `ANALYST` | Analyst | `analyst` | `analyst123` |
| `OPERATOR` | Operator | `operator` | `operator123` |
| `USER` | End User | `user` | `user123` |
| `GUEST` | Guest | `guest` | `guest123` |

## Nhóm sidebar (43 hệ thống)

Sidebar không hiển thị 43 hệ thống cùng lúc; nó gom chúng thành các nhóm:

```text
📊 Dashboard
📊 DATA          DATABASE, DBADC, SDAIS, ANALYTICS, SEARCH
📄 DOCUMENT      DMS, FMS, KMS, RMS, EXIM
🔐 SECURITY      SOC, SECURITY, UMS, AMS, AUD, LOG
⚙ OPERATIONS    WFS, TASK, SCHEDULER, QUEUE
📡 MONITORING    MON, NOC, ROC, NTS, BRS
🔌 INTEGRATION   API, INT, PLUGINS, CACHE
🛠 ADMIN         ADMIN, DEPLOY, TRANSLATION, PAYMENT
🧪 SUPPORT       TESTS, DOCS, SCRIPTS
```

## Phạm vi hệ thống của Portal

`SYSTEMS` vẫn là catalog giám sát đầy đủ gồm **44 hệ thống**, bao gồm `HUB`.
Ma trận Role Portal dùng đúng **43 mã** (có `CORE`, không có `HUB`, xem
`gui/role_portal.py::PORTAL_SYSTEM_CODES`). Mỗi vai trò chỉ nhận một tập con
của danh sách này qua `allowed_systems`.

## Quy tắc fail-closed của UI

- Không có role context hợp lệ: không cho điều hướng vào workspace.
- `allowed_views` rỗng: ẩn toàn bộ mục sidebar và menu View.
- `allowed_systems` rỗng: dashboard và SystemsView không hiển thị hệ thống.
- `can_manage_systems=False`: ẩn, vô hiệu hóa và chặn trước API đối với các
  lệnh khởi động, dừng và bảo trì.
- Router từ chối điều hướng khi chưa đăng nhập hoặc view ngoài phạm vi.
- Khi đăng xuất hoặc đăng nhập lỗi, context và mọi phạm vi quyền bị xóa.

Đây chỉ là phòng vệ phía client. Backend vẫn phải xác thực token và enforce
role/permission, system scope và quyền thay đổi trạng thái cho từng request.

## Cài đặt và chạy

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux/macOS
pip install -r requirements.txt

# Demo mode
python main.py

# Hoặc
python -m gui
```

Kết nối backend thật tại **Settings → API URL**, mặc định
`http://localhost:8000`.

## Kết nối toàn SDA qua root entry points

Từ thư mục gốc `SDA/`, `main.py` là entry point thống nhất để khởi động toàn
nền tảng (ủy quyền qua `_boot.py`):

```bash
cd SDA
python main.py            # Desktop GUI (06_GUI) — mặc định
python main.py --gui      # tường minh: Desktop GUI
python main.py --server   # API Gateway (03_API) demo
python main.py --cli      # CLI (systems/roles/users/info)

# Các entry point khác
python app.py             # alias cho GUI
python run.py             # runner tổng hợp
python cli.py info        # xem thông tin nền tảng
python server.py          # khởi động 03_API
```

Root `main.py` thiết lập `sys.path` để import package `gui` (06_GUI) và các
subsystem khác, nên có thể chạy từ thư mục gốc SDA mà không cần `cd` vào
`06_GUI`.

## Kiểm thử

```bash
python -m pytest tests/ -v
```

## Dependencies

- `PySide6>=6.6.0` — Qt for Python.
- `requests>=2.31.0` — HTTP client.
