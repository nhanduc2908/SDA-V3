# REQUIREMENTS — Tổng hợp file requirements cho toàn SDA

Tập trung các file `requirements*.txt` theo nhóm để dễ cài đặt từng phần.

## Các file

- `requirements-core.txt` — cho 01_CORE
- `requirements-database.txt` — cho 02_DATABASE
- `requirements-api.txt` — cho 03_API
- `requirements-gui.txt` — cho 06_GUI (desktop)
- `requirements-dev.txt` — công cụ phát triển (pytest, mypy, ...)
- `requirements-prod.txt` — phụ thuộc production

## Cách dùng

```bash
pip install -r REQUIREMENTS/requirements-gui.txt
```

> Lưu ý: mỗi subsystem vẫn giữ file `requirements.txt` riêng tại thư mục của
> nó (nguồn chuẩn). Thư mục này là nơi tổng hợp để cài theo nhóm.
