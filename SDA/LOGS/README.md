# LOGS — Thư mục log dùng chung cho toàn SDA

Lưu trữ các file log của các subsystem. Thư mục này thường được thêm vào
`.gitignore` vì log là dữ liệu sinh ra khi chạy, không phải mã nguồn.

## Các file log phổ biến

- `app.log` — log chung của ứng dụng
- `auth.log` — log xác thực (đăng nhập/đăng xuất)
- `error.log` — log lỗi
- `access.log` — log truy cập (API/web)

## Quy ước

- Mỗi subsystem có thể tạo file log riêng (ví dụ `06_GUI/logs/`).
- File sinh tự động khi chạy; không cần tạo trước bằng tay.
- Dùng `logging_setup.py` / `logging.yaml` ở root để cấu hình.
