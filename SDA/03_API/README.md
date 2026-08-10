# 🌐 API Gateway — Hệ Thống Cổng API Của SDA

> **Mã hệ thống:** API | **Phân lớp:** Hệ thống lõi (03)

## 📌 Tổng quan

**API Gateway** tập trung **routing** và **authentication** cho toàn hệ thống SDA.

## 🔑 5 VERSION API — Version 5 là SECRET KEY

| Version | Phương thức xác thực | Header |
|---------|---------------------|--------|
| **v1** | API Key | `X-API-Key` |
| **v2** | API Key | `X-API-Key` |
| **v3** | API Key | `X-API-Key` |
| **v4** | API Key | `X-API-Key` |
| **v5** | 🔒 **SECRET KEY** (bí mật) | `X-Secret-Key` |

> **v1-v4** dùng **API Key** thông thường.
> **v5** dùng **SECRET KEY** riêng — KHÔNG dùng API key, bảo mật hơn, chỉ client đặc biệt mới có.

## 📁 Cấu trúc

```
03_API/
├── __init__.py              # Export public API
├── requirements.txt
├── api/
│   ├── __init__.py
│   ├── constants.py          # API_VERSIONS, SECRET_KEY_VERSION, headers
│   ├── exceptions.py         # Ngoại lệ (auth, rate limit, not found)
│   ├── auth.py               # AuthManager, ApiKey/SecretKey/Token auth
│   ├── router.py             # APIRouter - điều phối route
│   ├── rate_limiter.py       # Giới hạn tốc độ request
│   ├── gateway.py            # APIGateway - cổng điều phối chính
│   └── __main__.py           # Entry point: python -m api
└── examples/
    └── example_usage.py      # Demo 5 versions
```

## 🚀 Cài đặt

```bash
cd 03_API
pip install -r requirements.txt
```

## ▶️ Chạy ví dụ

```bash
cd 03_API
python -m api
# hoặc
python examples/example_usage.py
```

## 💡 Sử dụng nhanh

```python
import asyncio
from api.auth import AuthManager, ApiCredential, AuthManager
from api.gateway import APIGateway, GatewayConfig
from api.constants import HEADER_API_KEY, HEADER_SECRET_KEY, SECRET_KEY_VERSION

async def main():
    auth = AuthManager()
    # API key cho v1-v4
    auth.register_credential(ApiCredential(
        client_id="client-a", name="A",
        api_key=AuthManager.generate_api_key(),
        allowed_versions=["v1","v2","v3","v4"],
    ))
    # SECRET KEY cho v5
    auth.register_secret_key("client-x", AuthManager.generate_secret_key())

    gw = APIGateway(auth_manager=auth, config=GatewayConfig())
    gw.register_route("users/info", "UMS", version="v1")

    # Gọi v1 bằng API Key
    r = await gw.dispatch("v1", "users/info", "GET",
                          headers={HEADER_API_KEY: "..."})
    # Gọi v5 bằng SECRET KEY
    r = await gw.dispatch(SECRET_KEY_VERSION, "users/info", "GET",
                          headers={HEADER_SECRET_KEY: "..."})

asyncio.run(main())
```

## 🛠️ Tính năng chính

| Thành phần | Mô tả |
|-----------|-------|
| **APIGateway** | Điều phối request, xác thực, rate-limit |
| **AuthManager** | Quản lý xác thực, routing theo version |
| **ApiKeyAuthenticator** | Xác thực API Key (v1-v4) |
| **SecretKeyAuthenticator** | 🔒 Xác thực Secret Key (v5) |
| **TokenAuthenticator** | Xác thực Bearer token |
| **APIRouter** | Đăng ký/tìm route |
| **RateLimiter** | Giới hạn tốc độ request |
| **RouteRegistry** | 📦 Đăng ký TOÀN BỘ API cho mọi hệ thống SDA |

## 🌐 ĐỦ API TẢI CÁC CHỨC NĂNG CỦA MỌI HỆ THỐNG

Gateway có **RouteRegistry** đăng ký **890 route** cho **5 versions** × CRUD resources của **30+ hệ thống**:

| Nhóm | Hệ thống | Resource API |
|------|----------|--------------|
| 🔐 Bảo mật | SOC, SECURITY, UMS, AMS, AUD, LOG | alerts, incidents, encryption, mfa, users, groups, roles, permissions, audit_logs, logs |
| 📊 Dữ liệu | DBADC, SDAIS, ANALYTICS, SEARCH | warehouse, etl_jobs, models, predictions, reports, trends, search, indices |
| 📂 Tài liệu | DMS, FMS, KMS, RMS, EXIM | documents, versions, files, uploads, articles, faqs, report_templates, generated, exports, imports |
| 🔄 Quy trình | WFS, TASK, SCHEDULER, QUEUE | workflows, approvals, tasks, jobs, messages |
| 📡 Giám sát | MON, NOC, ROC, NTS, BRS | metrics, alerts, network, resources, scaling, notifications, templates, backups, restores |
| 🛠️ Quản trị | ADMIN, DEPLOY, TRANSLATION, PAYMENT | settings, master_data, deployments, pipelines, translations, locales, transactions, invoices |
| 🧪 Phụ trợ | TESTS, DOCS | tests, docs |

```python
from api.routes import register_all_api

# Đăng ký toàn bộ API cho 5 versions
register_all_api(gateway, versions=["v1", "v2", "v3", "v4", "v5"])
```

## 🔄 Luồng xử lý request

```
Client → API Gateway (03_API)
   → Kiểm tra version (v1-v5)
   → Tìm route
   → Xác thực (v1-v4: API Key / v5: SECRET KEY)
   → Rate limiting
   → Điều phối đến target service
