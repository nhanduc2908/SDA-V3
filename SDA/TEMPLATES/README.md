# TEMPLATES — Mẫu cấu hình và tài liệu dùng chung cho toàn SDA

Chứa các template cấu hình, logging, và tài liệu chuẩn để các subsystem tái sử
dụng khi khởi tạo.

## Các file

- `config.example.yaml` — mẫu cấu hình chung
- `logging.example.yaml` — mẫu cấu hình logging
- `README.md` — tài liệu này

## Cách dùng

Copy template sang thư mục subsystem và chỉnh cho phù hợp:

```bash
cp TEMPLATES/config.example.yaml 06_GUI/config.yaml
cp TEMPLATES/logging.example.yaml 06_GUI/logging.yaml
