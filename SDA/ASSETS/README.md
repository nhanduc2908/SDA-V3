# ASSETS — Tài nguyên dùng chung cho toàn SDA

Thư mục này chứa các tài nguyên tĩnh (icons, images, fonts) dùng chung cho
các subsystem giao diện (GUI Tkinter, Web UI, Dashboard, Mobile).

## Cấu trúc đề xuất

```text
ASSETS/
├── icons/          # Icon cho ứng dụng (app.ico, login.png, logout.png, ...)
│   └── roles/      # Icon theo vai trò (admin, user, guest, ...)
├── images/         # Hình ảnh minh họa (logo, banner, ...)
├── fonts/          # Font chữ tùy chỉnh
└── README.md       # Tài liệu này
```

## Ghi chú

- Các file thực sự (`.png`, `.ico`, `.ttf`) nên được thêm vào đây khi có.
- Nếu subsystem cần tài nguyên riêng, đặt trong `resources/` của subsystem đó
  (ví dụ `06_GUI/resources/`), còn thư mục này dành cho tài nguyên dùng chung.
