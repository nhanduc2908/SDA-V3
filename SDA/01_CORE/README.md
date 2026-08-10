# 🏗️ Core System — Hệ Thống Lõi Của SDA

> **Mã hệ thống:** CORE | **Phân lớp:** Hệ thống lõi (01)

## 📌 Tổng quan

**Core System** là trái tim của toàn bộ hệ thống SDA. Nền tảng xử lý logic chung, cung cấp các dịch vụ hạ tầng nền tảng cho **43 hệ thống còn lại**.

## 📁 Cấu trúc

```
01_CORE/
├── __init__.py              # Export public API
├── requirements.txt          # Dependencies
├── core/
│   ├── __init__.py
│   ├── bootstrap.py          # Khởi tạo & khởi động ứng dụng
│   ├── lifecycle.py          # Quản lý vòng đời ứng dụng
│   ├── dependencies.py       # Dependency Injection container
│   ├── event_bus.py          # Event bus nội bộ
│   ├── config.py             # Quản lý cấu hình
│   ├── constants.py          # Hằng số dùng chung
│   ├── exceptions.py         # Hệ thống ngoại lệ chuẩn
│   ├── base_service.py       # Lớp service nền tảng
│   ├── base_repository.py    # Lớp repository nền tảng
│   ├── base_controller.py    # Lớp controller nền tảng (FastAPI)
│   ├── logging_setup.py      # Thiết lập logging
│   ├── __main__.py           # Entry point: python -m core
│   └── examples_runner.py    # Chạy ví dụ
└── examples/
    └── example_usage.py      # Ví dụ minh họa sử dụng
```

## 🚀 Cài đặt

```bash
cd 01_CORE
pip install -r requirements.txt
```

## ▶️ Chạy ví dụ

```bash
# Từ thư mục 01_CORE
python -m core          # qua examples_runner
# hoặc
python examples/example_usage.py
```

## 💡 Sử dụng nhanh

```python
from core import bootstrap, BaseService, BaseRepository

# Khởi tạo ứng dụng
app = bootstrap()

# Đăng ký service với DI
container.register(MyRepository, lifetime=ServiceLifetime.SINGLETON)
container.register(MyService, lifetime=ServiceLifetime.SINGLETON)

# Giải quyết service
service = container.resolve(MyService)

# Khởi động
app.start()
app.shutdown()
```

## 🛠️ Thành phần chính

| Thành phần | Mô tả |
|-----------|-------|
| **bootstrap** | Khởi tạo CoreApplication, nạp config, setup logging |
| **lifecycle** | Quản lý startup/shutdown tuần tự các hook |
| **dependencies** | DI container (singleton/scoped/transient) |
| **event_bus** | Publish/Subscribe truyền thông nội bộ |
| **exceptions** | Hệ thống ngoại lệ chuẩn hóa |
| **base_service** | Lớp service nghiệp vụ nền tảng |
| **base_repository** | Lớp truy cập dữ liệu nền tảng |
| **base_controller** | Lớp controller FastAPI nền tảng |
