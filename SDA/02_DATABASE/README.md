# 🗄️ Database System — Hệ Thống Lưu Trữ Dữ Liệu Của SDA

> **Mã hệ thống:** DATABASE | **Phân lớp:** Hệ thống lõi (02)

## 📌 Tổng quan

**Database System** quản lý dữ liệu của hệ thống SDA sử dụng **LOCAL STORAGE** — **KHÔNG sử dụng CSDL**.

Dữ liệu được **import** từ các file (JSON/CSV/YAML) và lưu trữ dạng **JSON files** trong thư mục local.

## 📁 Cấu trúc

```
02_DATABASE/
├── __init__.py              # Export public API
├── requirements.txt          # Dependencies
├── database/
│   ├── __init__.py
│   ├── constants.py          # Hằng số, ImportFormat, StorageMode
│   ├── exceptions.py         # Ngoại lệ hệ thống
│   ├── local_storage.py      # LocalStorage + LocalStorageCollection
│   ├── importer.py           # DataImporter - import dữ liệu
│   ├── manager.py            # DatabaseManager - API thống nhất
│   └── __main__.py           # Entry point: python -m database
├── examples/
│   └── example_usage.py      # Ví dụ minh họa
└── storage/                  # (Tự tạo) Dữ liệu JSON lưu tại đây
    └── data/                 # Các collection JSON files
```

## 🚀 Cài đặt

```bash
cd 02_DATABASE
pip install -r requirements.txt
```

## ▶️ Chạy ví dụ

```bash
cd 02_DATABASE
python -m database
# hoặc
python examples/example_usage.py
```

## 💡 Sử dụng nhanh

### Lưu trữ local (Local Storage)
```python
from database.local_storage import LocalStorage, StorageFilter

storage = LocalStorage()
users = storage.collection("users")

# CRUD
users.insert({"id": "u1", "name": "Alice"})
user = users.get("u1")
users.update("u1", {"name": "Bob"})
users.delete("u1")

# Lọc
filt = StorageFilter(equals={"status": "active"})
active = users.list(filters=filt)
```

### Import dữ liệu (không cần CSDL)
```python
from database.manager import db
from database.importer import ImportConfig

# Import từ file JSON
result = db.import_json(
    "products.json",
    ImportConfig(collection_name="products"),
)
print(result.message)  # "Imported 3 records successfully"
```

## 📦 Dữ liệu được lưu đâu?

| Nơi lưu | Đường dẫn |
|---------|-----------|
| Data dir | `02_DATABASE/storage/data/` |
| Collection `users` | `storage/data/users.json` |
| Collection `products` | `storage/data/products.json` |

## 🛠️ Tính năng chính

| Thành phần | Mô tả |
|-----------|-------|
| **LocalStorage** | Quản lý nhiều collection (JSON files) |
| **LocalStorageCollection** | CRUD, lọc, phân trang, sắp xếp |
| **DataImporter** | Import từ JSON, CSV, YAML |
| **ImportConfig** | Cấu hình import (id_field, mapping, mode) |
| **DatabaseManager** | API thống nhất cho toàn hệ thống |
| **StorageMode** | APPEND / OVERWRITE / UPSERT |
