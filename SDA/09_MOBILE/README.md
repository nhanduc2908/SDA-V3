# 09_MOBILE — Mobile Application (React Native)

Ứng dụng di động cho hệ thống **SDA (Smart Data Analytics)** — cho phép người dùng truy cập và quản lý toàn bộ hệ thống 44 microservices thông qua thiết bị di động.

## 🚀 Tính năng

- **Đăng nhập** — Xác thực người dùng (demo: `admin/admin123`, `user/user123`)
- **Dashboard** — KPI cards, trạng thái 44 hệ thống
- **Quản lý hệ thống** — Danh sách 44 hệ thống, tìm kiếm, lọc, chuyển trạng thái
- **Cảnh báo** — Danh sách cảnh báo, lọc theo mức độ
- **Hoạt động** — Nhật ký hoạt động, lọc theo loại
- **Cài đặt** — Cấu hình API URL, chế độ demo
- **Chế độ demo** — Hoạt động offline không cần backend

## 🛠️ Công nghệ

- **React Native** — Framework mobile
- **React Navigation** — Điều hướng (Stack + Bottom Tabs)
- **Axios** — HTTP client
- **Jest** — Kiểm thử

## 📦 Cài đặt

```bash
npm install
```

## ▶️ Chạy ứng dụng

```bash
# Chạy Metro bundler
npm start

# Chạy trên Android
npm run android

# Chạy trên iOS
npm run ios
```

## 🔑 Tài khoản demo

| Tài khoản | Mật khẩu | Vai trò |
|-----------|----------|---------|
| `admin` | `admin123` | Quản trị viên |
| `user` | `user123` | Người dùng |

## 🧪 Kiểm thử

```bash
npm test
```

## 📁 Cấu trúc

```
09_MOBILE/
├── App.js                  # Điểm khởi đầu
├── index.js                # Entry point
├── src/
│   ├── constants/          # Hằng số, enums, 44 hệ thống
│   ├── services/           # API client, auth
│   ├── screens/            # Màn hình
│   ├── components/         # Component dùng chung
│   ├── navigation/         # Điều hướng
│   └── theme/              # Màu sắc, styles
├── __tests__/              # Kiểm thử
└── examples/               # Ví dụ sử dụng
