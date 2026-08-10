# 🏗️ HỆ THỐNG CORE — SPECIFICATION CHI TIẾT

> **Mã hệ thống:** CORE | **Tên đầy đủ:** Core System | **Phân lớp:** Hệ thống lõi (01)

---

## 1. TỔNG QUAN

| Thuộc tính | Giá trị |
|-----------|---------|
| **Mã hệ thống** | CORE |
| **Tên đầy đủ** | Core System |
| **Phân lớp** | Hệ thống lõi (Hệ thống số 01) |
| **Ví trí** | Tầng Core Service Layer |
| **Vai trò** | Lõi dùng chung, xử lý logic nền tảng |

**Core System** là **trái tim** của toàn bộ hệ thống SDA. Đây là nền tảng xử lý logic chung, cung cấp các dịch vụ hạ tầng nền tảng mà **tất cả 43 hệ thống còn lại** đều phụ thuộc vào. Mọi microservice trong hệ thống đều được xây dựng dựa trên nền tảng và các tiêu chuẩn mà Core định nghĩa.

---

## 2. VAI TRÒ CHI TIẾT

Core System đảm nhiệm **5 vai trò chiến lược** trong kiến trúc tổng thể:

### 2.1. Nền tảng khởi tạo ứng dụng
- Là **nơi khởi động** (bootstrap) chính của toàn hệ thống
- Quản lý **vòng đời ứng dụng** (application lifecycle)
- Điều phối việc khởi động tuần tự các thành phần
- Cung cấp cơ chế **khởi tạo an toàn** và khôi phục lỗi

### 2.2. Lõi xử lý logic chung
- Tập trung **logic nghiệp vụ dùng chung** cho mọi hệ thống
- Định nghĩa **luồng xử lý chuẩn** cho các tác vụ phổ biến
- Giảm **trùng lặp code** giữa các microservice
- Đảm bảo **tính nhất quán** trong xử lý nghiệp vụ

### 2.3. Bộ khung (Framework) chuẩn hóa
- Định nghĩa **cấu trúc chuẩn** cho mọi microservice
- Cung cấp **base class** và **interface** dùng chung
- Chuẩn hóa **cách viết code** trên toàn hệ thống
- Đảm bảo **khả năng mở rộng** và bảo trì

### 2.4. Trung tâm hạ tầng dịch vụ
- Quản lý **dependency injection** container
- Cung cấp **event bus** nội bộ cho giao tiếp
- Quản lý **service registry** và discovery
- Điều phối tài nguyên dùng chung

### 2.5. Trung tâm xử lý lỗi & ngoại lệ
- **Xử lý lỗi tập trung** thống nhất
- Định nghĩa **hệ thống mã lỗi** chuẩn
- Chuyển đổi lỗi thành **response chuẩn hóa**
- Ghi nhận và **theo dõi ngoại lệ** toàn hệ thống

---

## 3. KIẾN TRÚC NỘI BỘ

```
┌─────────────────────────────────────────────────────────────┐
│                    CORE SYSTEM (01_CORE)                    │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │              APPLICATION BOOTSTRAPPER                 │ │
│  │      Khởi động - Lifecycle - Configuration Load       │ │
│  └───────────────────────────────────────────────────────┘ │
│                           │                                │
│  ┌───────────────────────────────────────────────────────┐ │
│  │              DEPENDENCY INJECTION (DI)                │ │
│  │         Service Container - Resolver - Factory        │ │
│  └───────────────────────────────────────────────────────┘ │
│                           │                                │
│  ┌───────────────┐  ┌───────────────┐  ┌───────────────┐   │
│  │  BASE SEVICES │  │  CORE LOGIC   │  │  ERROR CORE   │   │
│  │  Interface    │  │  Shared Biz   │  │  Exception    │   │
│  │  Base Class   │  │  Logic Layer  │  │  Handler      │   │
│  └───────────────┘  └───────────────┘  └───────────────┘   │
│                           │                                │
│  ┌───────────────────────────────────────────────────────┐ │
│  │                 EVENT BUS & MESSAGING                 │ │
│  │        Event Emitter - Subscriber - Mediator          │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
              │                 │                 │
              ▼                 ▼                 ▼
        01_CORE           02_DATABASE         03_API
        (Base)            (Kết nối)          (Gateway)
```

---

## 4. CHỨC NĂNG CHÍNH

### 4.1. Quản lý vòng đời ứng dụng (Application Lifecycle)

| Chức năng | Mô tả chi tiết |
|-----------|---------------|
| **Khởi tạo** | Khởi động tuần tự các thành phần theo thứ tự ưu tiên |
| **Cấu hình load** | Nạp cấu hình từ Config System khi khởi động |
| **Validation** | Kiểm tra tính hợp lệ của cấu hình trước khi chạy |
| **Shutdown** | Đóng ứng dụng an toàn, giải phóng tài nguyên |
| **Graceful restart** | Khởi động lại mượt mà không mất kết nối |

### 4.2. Dependency Injection Container

| Chức năng | Mô tả chi tiết |
|-----------|---------------|
| **Đăng ký dịch vụ** | Đăng ký các service với vòng đời (singleton, scoped, transient) |
| **Giải quyết phụ thuộc** | Tự động khởi tạo và inject dependency |
| **Lazy loading** | Chỉ khởi tạo service khi thực sự cần dùng |
| **Factory pattern** | Tạo đối tượng phức tạp theo nhu cầu |
| **Service location** | Cung cấp cơ chế truy xuất service động |

### 4.3. Lõi logic nghiệp vụ chung

| Chức năng | Mô tả chi tiết |
|-----------|---------------|
| **Business rules** | Định nghĩa các quy tắc nghiệp vụ dùng chung |
| **Validation logic** | Bộ xác thực dữ liệu nghiệp vụ chuẩn |
| **Data processing** | Các thuật toán xử lý dữ liệu dùng chung |
| **State management** | Quản lý trạng thái nghiệp vụ thống nhất |
| **Transaction logic** | Logic giao tác dùng chung nhiều service |

### 4.4. Hệ thống lỗi & ngoại lệ

| Chức năng | Mô tả chi tiết |
|-----------|---------------|
| **Exception hierarchy** | Phân cấp ngoại lệ chuẩn cho mọi service |
| **Error handler** | Xử lý lỗi tập trung, thống nhất |
| **Error codes** | Hệ thống mã lỗi chuẩn hóa toàn hệ thống |
| **Response mapping** | Chuyển lỗi thành response HTTP chuẩn |
| **Logging** | Ghi nhận lỗi chi tiết phục vụ điều tra |
| **Retry logic** | Cơ chế thử lại khi gặp lỗi tạm thời |

### 4.5. Event Bus nội bộ

| Chức năng | Mô tả chi tiết |
|-----------|---------------|
| **Event emission** | Phát sự kiện ra bus nội bộ |
| **Subscription** | Đăng ký lắng nghe sự kiện |
| **Mediator pattern** | Điều phối giao tiếp giữa các module |
| **Async processing** | Xử lý sự kiện bất đồng bộ |
| **Event logging** | Ghi nhận lịch sử sự kiện |

### 4.6. Base Services & Interface

| Chức năng | Mô tả chi tiết |
|-----------|---------------|
| **BaseController** | Lớp controller chuẩn cho mọi service |
| **BaseService** | Lớp service nền tảng kế thừa |
| **BaseRepository** | Lớp truy cập dữ liệu chuẩn |
| **BaseModel** | Lớp model nền tảng |
| **Interface contracts** | Hợp đồng interface giữa các module |
| **DTO definitions** | Định nghĩa đối tượng truyền dữ liệu chung |

---

## 5. MÔ HÌNH TƯƠNG TÁC VỚI HỆ THỐNG KHÁC

```
┌────────────────────────────────────────────────────────────┐
│                    MICROSERVICE KHÁC                       │
│    (UMS, AMS, DMS, WFS, ... 43 hệ thống còn lại)          │
└────────────────────────────┬───────────────────────────────┘
                             │
                 Khởi tạo / Kế thừa / Sử dụng
                             │
                             ▼
┌────────────────────────────────────────────────────────────┐
│                    CORE SYSTEM (01_CORE)                   │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  • Base Class & Interface (kế thừa)                 │ │
│  │  • DI Container (inject dependency)                 │ │
│  │  • Error Handling (xử lý lỗi chuẩn)                │ │
│  │  • Event Bus (giao tiếp nội bộ)                    │ │
│  │  • Lifecycle (quản lý vòng đời)                    │ │
│  └──────────────────────────────────────────────────────┘ │
└────────────────────────────┬───────────────────────────────┘
                             │
           Sử dụng cấu hình từ / ghi log qua
                             │
              ┌──────────────┴──────────────┐
              ▼                             ▼
┌──────────────────────┐        ┌──────────────────────┐
│  05_CONFIG           │        │  19_LOG              │
│  Configuration Sysm  │        │  Logging System      │
└──────────────────────┘        └──────────────────────┘
```

---

## 6. CÔNG NGHỆ & CÔNG CỤ

### 6.1. Ngôn ngữ & Framework
- **Python** — ngôn ngữ chính (backend)
- **FastAPI** — framework web chuẩn
- **Pydantic** — validation & serialization
- **PySide6** — hỗ trợ desktop khi cần

### 6.2. Các thành phần hạ tầng
- **Dependency Injection** — container quản lý service
- **Service Registry** — đăng ký & khám phá dịch vụ
- **Event Bus** — truyền thông nội bộ
- **Thread Management** — quản lý luồng xử lý
- **Async/Await** — xử lý bất đồng bộ

### 6.3. Tích hợp
- **Config System** (05) — nạp cấu hình
- **Logging System** (19) — ghi log lỗi
- **Database System** (02) — truy cập dữ liệu
- **Shared Library** (04) — tiện ích dùng chung

---

## 7. CÁC FILE CHÍNH TRONG 01_CORE

| File / Thư mục | Chức năng dự kiến |
|----------------|-------------------|
| `bootstrap.py` | Khởi tạo & khởi động ứng dụng |
| `lifecycle.py` | Quản lý vòng đời ứng dụng |
| `dependencies.py` | Đăng ký DI container |
| `base_controller.py` | Lớp controller nền tảng |
| `base_service.py` | Lớp service nền tảng |
| `base_repository.py` | Lớp repository nền tảng |
| `exceptions.py` | Hệ thống ngoại lệ chuẩn |
| `error_handler.py` | Xử lý lỗi tập trung |
| `event_bus.py` | Event bus nội bộ |
| `interfaces.py` | Interface contracts |
| `constants.py` | Hằng số dùng chung |

---

## 8. LỢI ÍCH MÀ CORE MANG LẠI

### 8.1. Tính nhất quán
- Toàn hệ thống dùng **chung một chuẩn** code
- Logic nghiệp vụ thống nhất, giảm sai khác

### 8.2. Giảm trùng lặp
- Code dùng chung tập trung tại Core
- Các service không cần viết lại logic nền tảng

### 8.3. Dễ bảo trì
- Thay đổi chỉ cần sửa tại một nơi
- Cập nhật chuẩn đồng bộ toàn hệ thống

### 8.4. Dễ mở rộng
- Kiến trúc pluggable, thêm service mới dễ dàng
- Module mới chỉ cần tuân theo chuẩn Core

### 8.5. Tăng độ ổn định
- Xử lý lỗi tập trung, giảm sự cố
- Quản lý vòng đời chặt chẽ, khởi động an toàn

### 8.6. Tăng tốc phát triển
- Lập trình viên tập trung logic nghiệp vụ
- Không cần viết lại hạ tầng nền tảng

---

## 9. CHỈ TIÊU HIỆU NĂNG & CHẤT LƯỢNG

| Chỉ tiêu | Mục tiêu |
|----------|----------|
| **Thời gian khởi động** | < 5 giây |
| **Thời gian phản hồi** | < 100ms (nội bộ) |
| **Độ khả dụng (Uptime)** | 99.9% |
| **Độ bao phủ test** | > 90% |
| **Mức sử dụng CPU** | Tối ưu, < 30% nhàn rỗi |

---

## 10. TÓM TẮT

**Core System (01_CORE)** là nền tảng lõi của toàn hệ thống SDA, đóng vai trò:
- 🎯 **Trái tim** điều phối toàn bộ hệ thống
- 🏗️ Nền tảng khởi tạo & quản lý vòng đời ứng dụng
- 🧩 Bộ khung chuẩn hóa cho mọi microservice
- 🔧 Trung tâm xử lý lỗi & dependency injection
- 📡 Trung tâm event bus giao tiếp nội bộ

Mọi hệ thống trong 44 hệ thống của SDA đều được xây dựng dựa trên nền tảng Core, đảm bảo **tính nhất quán, khả năng mở rộng và độ ổn định cao** cho toàn bộ kiến trúc.

---

**🚀 Core System — Nền tảng vững chắc cho toàn hệ thống SDA!**
