# 07_WUI — Web Application (FastAPI)

Giao diện web cho hệ thống **SDA (Smart Data Analytics)** — cho phép người dùng truy cập và quản lý toàn bộ hệ thống 44 microservices thông qua trình duyệt.

## 🚀 Tính năng

- **Đăng nhập** — Xác thực người dùng (demo: `admin/admin123`, `user/user123`)
- **Dashboard** — KPI cards, biểu đồ (Chart.js), trạng thái 44 hệ thống
- **Quản lý hệ thống** — Bảng 44 hệ thống, tìm kiếm, lọc, chuyển trạng thái
- **Quản lý người dùng** — CRUD người dùng, phân vai trò
- **Báo cáo** — Tạo và xuất báo cáo CSV
- **Logs** — Xem log hệ thống, lọc theo mức độ, tự động làm mới
- **Chế độ demo** — Hoạt động offline không cần backend

## 🛠️ Công nghệ

- **FastAPI** — Web framework
- **Uvicorn** — ASGI server
- **Jinja2** — Template engine
- **Chart.js** — Biểu đồ (CDN)
- **CSS** — Dark theme tùy chỉnh

## 📦 Cài đặt

```bash
pip install -r requirements.txt
```

## ▶️ Chạy ứng dụng

```bash
# Cách 1: Chạy trực tiếp
python main.py

# Cách 2: Chạy qua module
python -m web

# Cách 3: Chạy bằng uvicorn
uvicorn web.app:create_app --factory --host 0.0.0.0 --port 8080
```

Truy cập: **http://localhost:8080**

## 🔑 Tài khoản demo

| Tài khoản | Mật khẩu | Vai trò |
|-----------|----------|---------|
| `admin` | `admin123` | Quản trị viên |
| `user` | `user123` | Người dùng |

## 🧪 Kiểm thử

```bash
python -m pytest tests/ -v
```

## 📁 Cấu trúc

```
07_WUI/
├── main.py                 # Entry point
├── web/
│   ├── app.py              # FastAPI app factory
│   ├── constants.py        # Hằng số, enums, 44 hệ thống
│   ├── config.py           # Cấu hình
│   ├── api_client.py       # API client (demo fallback)
│   ├── routes/             # API routes
│   ├── middleware/         # Auth middleware
│   ├── static/             # CSS, JS
│   └── templates/          # HTML templates
├── examples/               # Ví dụ sử dụng
└── tests/                  # Kiểm thử
