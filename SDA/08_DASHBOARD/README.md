# 🚀 SDA/08_DASHBOARD — Dashboard System

> **Dashboard System** — Bảng điều khiển trực quan (visual control panel) cho hệ thống SDA.

## 📋 Tổng quan

Hệ thống Dashboard cung cấp giao diện trực quan để giám sát toàn bộ 44 hệ thống thành phần của SDA theo thời gian thực, bao gồm:

- **Tổng quan (Overview)**: KPI cards, biểu đồ trạng thái, CPU/memory theo nhóm
- **Hệ thống (Systems)**: Bảng trạng thái 44 hệ thống với bộ lọc
- **Cảnh báo (Alerts)**: Danh sách cảnh báo hệ thống theo mức độ
- **Hoạt động (Activity)**: Nhật ký hoạt động gần đây

## 🚀 Khởi động

```bash
# Cài đặt dependencies
pip install -r requirements.txt

# Chạy ứng dụng
python main.py
# hoặc
uvicorn dashboard.app:app --host 0.0.0.0 --port 8081 --reload
```

Truy cập: http://localhost:8081

## 🔑 Tài khoản demo

| Tài khoản | Mật khẩu | Vai trò |
|-----------|----------|---------|
| `admin` | `admin123` | Quản trị viên |
| `user` | `user123` | Người dùng |

## 🏗️ Cấu trúc

```
08_DASHBOARD/
├── main.py                 # Entry point
├── dashboard/
│   ├── app.py              # FastAPI app factory
│   ├── constants.py        # 44 hệ thống, trạng thái, màu sắc
│   ├── config.py           # Cấu hình
│   ├── data_provider.py    # Data provider (demo + API)
│   ├── exceptions.py       # Exceptions
│   ├── logging_setup.py    # Logging
│   ├── middleware/         # Auth middleware
│   └── routes/             # API routes
├── static/                 # CSS, JS
├── templates/              # Jinja2 templates
├── examples/               # Ví dụ sử dụng
└── tests/                  # Kiểm thử
```

## 🔌 API Endpoints

| Method | Path | Mô tả |
|--------|------|-------|
| POST | `/api/v1/auth/login` | Đăng nhập |
| POST | `/api/v1/auth/logout` | Đăng xuất |
| GET | `/api/v1/overview` | Dữ liệu KPI tổng quan |
| GET | `/api/v1/systems` | Danh sách 44 hệ thống |
| GET | `/api/v1/charts` | Dữ liệu biểu đồ |
| GET | `/api/v1/alerts` | Danh sách cảnh báo |
| GET | `/api/v1/activity` | Nhật ký hoạt động |
| GET | `/health` | Kiểm tra sức khỏe |

## 🧪 Kiểm thử

```bash
python -m pytest tests -v
```

## 📄 Giấy phép

MIT License
