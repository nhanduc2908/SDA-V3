# ============================================================
# systems_config.py - CẤU HÌNH 43 HỆ THỐNG SDA
# Tích hợp 43 hệ thống vào dashboard hoàn chỉnh
# ============================================================

# 10 NHÓM HỆ THỐNG
SYSTEM_GROUPS = {
    "core":        {"name": "🏗️ Hệ thống lõi",        "color": "#64ffda", "icon": "🏗️"},
    "interface":   {"name": "🖥️ Giao diện",           "color": "#74b9ff", "icon": "🖥️"},
    "security":    {"name": "🛡️ Bảo mật",             "color": "#ffd93d", "icon": "🛡️"},
    "data":        {"name": "📊 Dữ liệu",             "color": "#a29bfe", "icon": "📊"},
    "document":    {"name": "📂 Tài liệu",            "color": "#fd79a8", "icon": "📂"},
    "workflow":    {"name": "🔄 Quy trình",           "color": "#00cec9", "icon": "🔄"},
    "monitoring":  {"name": "📡 Giám sát",            "color": "#fdcb6e", "icon": "📡"},
    "integration": {"name": "🔌 Tích hợp",            "color": "#00b894", "icon": "🔌"},
    "admin":       {"name": "🛠️ Quản trị",            "color": "#ff6b6b", "icon": "🛠️"},
    "support":     {"name": "🧪 Phụ trợ",             "color": "#dfe6e9", "icon": "🧪"},
}

# 43 HỆ THỐNG SDA
SYSTEMS = [
    # ===== HỆ THỐNG LÕI (1-5) =====
    {"code": "CORE",       "name": "Core System",                  "group": "core",       "icon": "⚙️", "port": 8000,  "desc": "Lõi dùng chung, xử lý logic nền tảng", "path": "01_CORE"},
    {"code": "DATABASE",   "name": "Database System",              "group": "core",       "icon": "🗄️", "port": 5432,  "desc": "Kết nối & quản lý CSDL", "path": "02_DATABASE"},
    {"code": "API",        "name": "API Gateway",                  "group": "core",       "icon": "🌐", "port": 8080,  "desc": "Tập trung routing, authentication", "path": "03_API"},
    {"code": "SHARED",     "name": "Shared Library",               "group": "core",       "icon": "📚", "port": 0,     "desc": "Thư viện dùng chung", "path": "04_SHARED"},
    {"code": "CONFIG",     "name": "Configuration System",         "group": "core",       "icon": "📐", "port": 0,     "desc": "Quản lý cấu hình hệ thống", "path": "05_CONFIG"},

    # ===== HỆ THỐNG GIAO DIỆN (6-9) =====
    {"code": "GUI",        "name": "Desktop Application",          "group": "interface",  "icon": "🖥️", "port": 3000,  "desc": "Giao diện desktop (PyQt5)", "path": "06_GUI"},
    {"code": "WUI",        "name": "Web Application",              "group": "interface",  "icon": "🌍", "port": 3001,  "desc": "Giao diện web (FastAPI)", "path": "07_WUI"},
    {"code": "DASHBOARD",  "name": "Dashboard System",             "group": "interface",  "icon": "📈", "port": 3002,  "desc": "Tổng hợp KPI, biểu đồ real-time", "path": "08_DASHBOARD"},
    {"code": "MOBILE",     "name": "Mobile Application",           "group": "interface",  "icon": "📱", "port": 3003,  "desc": "Ứng dụng di động (React Native)", "path": "09_MOBILE"},

    # ===== HỆ THỐNG BẢO MẬT (10-15) =====
    {"code": "SOC",        "name": "Security Operations Center",   "group": "security",   "icon": "🛡️", "port": 0,     "desc": "Giám sát an ninh, phát hiện xâm nhập", "path": "14_SOC"},
    {"code": "SECURITY",   "name": "Security System",              "group": "security",   "icon": "🔐", "port": 0,     "desc": "Mã hóa, MFA, bảo mật ứng dụng", "path": "15_SECURITY"},
    {"code": "UMS",        "name": "User Management System",       "group": "security",   "icon": "👥", "port": 0,     "desc": "Quản lý người dùng, nhóm", "path": "16_UMS"},
    {"code": "AMS",        "name": "Access Management System",     "group": "security",   "icon": "🔑", "port": 0,     "desc": "Phân quyền truy cập (RBAC)", "path": "17_AMS"},
    {"code": "AUD",        "name": "Audit System",                 "group": "security",   "icon": "📝", "port": 0,     "desc": "Kiểm tra, theo dõi hành vi", "path": "18_AUD"},
    {"code": "LOG",        "name": "Logging System",               "group": "security",   "icon": "📃", "port": 0,     "desc": "Thu thập, quản lý log tập trung", "path": "19_LOG"},

    # ===== HỆ THỐNG DỮ LIỆU (16-19) =====
    {"code": "DBADC",      "name": "Database Analytics & DC",      "group": "data",       "icon": "🏢", "port": 0,     "desc": "Data Warehouse, ETL", "path": "20_DBADC"},
    {"code": "SDAIS",      "name": "Smart Data Analytics Intelligent System", "group": "data", "icon": "🤖", "port": 11434, "desc": "AI/ML, phân tích thông minh", "path": "21_SDAIS"},
    {"code": "ANALYTICS",  "name": "Analytics System",             "group": "data",       "icon": "📊", "port": 8004,  "desc": "Thống kê, dashboard nghiệp vụ", "path": "22_ANALYTICS"},
    {"code": "SEARCH",     "name": "Search System",                "group": "data",       "icon": "🔍", "port": 8005,  "desc": "Tìm kiếm nâng cao (Elasticsearch)", "path": "23_SEARCH"},

    # ===== HỆ THỐNG TÀI LIỆU (20-24) =====
    {"code": "DMS",        "name": "Document Management System",   "group": "document",   "icon": "📄", "port": 0,     "desc": "Quản lý văn bản, tài liệu", "path": "24_DMS"},
    {"code": "FMS",        "name": "File Management System",       "group": "document",   "icon": "📁", "port": 0,     "desc": "Quản lý file, lưu trữ", "path": "25_FMS"},
    {"code": "KMS",        "name": "Knowledge Management System",  "group": "document",   "icon": "💡", "port": 0,     "desc": "Quản lý tri thức, wiki", "path": "26_KMS"},
    {"code": "RMS",        "name": "Report Management System",     "group": "document",   "icon": "📑", "port": 0,     "desc": "Tạo, xuất báo cáo", "path": "27_RMS"},
    {"code": "EXIM",       "name": "Export/Import System",         "group": "document",   "icon": "📦", "port": 0,     "desc": "Xuất nhập dữ liệu hàng loạt", "path": "28_EXIM"},

    # ===== HỆ THỐNG QUY TRÌNH (25-28) =====
    {"code": "WFS",        "name": "Workflow System",              "group": "workflow",   "icon": "🔄", "port": 0,     "desc": "Quản lý quy trình, phê duyệt", "path": "29_WFS"},
    {"code": "TASK",       "name": "Task Management System",       "group": "workflow",   "icon": "✅", "port": 0,     "desc": "Quản lý công việc, tiến độ", "path": "30_TASK"},
    {"code": "SCHEDULER",  "name": "Scheduler System",             "group": "workflow",   "icon": "⏰", "port": 0,     "desc": "Lên lịch tác vụ tự động", "path": "31_SCHEDULER"},
    {"code": "QUEUE",      "name": "Queue System",                 "group": "workflow",   "icon": "📬", "port": 5672,  "desc": "Xử lý bất đồng bộ", "path": "32_QUEUE"},

    # ===== HỆ THỐNG GIÁM SÁT (29-33) =====
    {"code": "MON",        "name": "Monitoring System",            "group": "monitoring", "icon": "📡", "port": 0,     "desc": "Giám sát hệ thống, performance", "path": "33_MON"},
    {"code": "NOC",        "name": "Network Operations Center",    "group": "monitoring", "icon": "🕸️", "port": 0,     "desc": "Giám sát mạng, kết nối", "path": "34_NOC"},
    {"code": "ROC",        "name": "Resource Optimization Center", "group": "monitoring", "icon": "⚡", "port": 0,     "desc": "Tối ưu tài nguyên, scaling", "path": "35_ROC"},
    {"code": "NTS",        "name": "Notification System",          "group": "monitoring", "icon": "🔔", "port": 0,     "desc": "Thông báo (Email, SMS, Push)", "path": "36_NTS"},
    {"code": "BRS",        "name": "Backup & Recovery System",     "group": "monitoring", "icon": "💾", "port": 0,     "desc": "Sao lưu, phục hồi dữ liệu", "path": "37_BRS"},

    # ===== HỆ THỐNG TÍCH HỢP (34-36) =====
    {"code": "INT",        "name": "Integration System",           "group": "integration","icon": "🔌", "port": 8002,  "desc": "Kết nối hệ thống bên ngoài", "path": "11_INT"},
    {"code": "PLUGINS",    "name": "Plugin System",                "group": "integration","icon": "🧩", "port": 8003,  "desc": "Quản lý plugin mở rộng", "path": "12_PLUGINS"},
    {"code": "CACHE",      "name": "Cache System",                 "group": "integration","icon": "⚡", "port": 6379,  "desc": "Bộ nhớ đệm (Redis)", "path": "13_CACHE"},

    # ===== HỆ THỐNG QUẢN TRỊ (37-40) =====
    {"code": "ADMIN",      "name": "Administration System",        "group": "admin",      "icon": "🛠️", "port": 0,     "desc": "Quản trị hệ thống", "path": "38_ADMIN"},
    {"code": "DEPLOY",     "name": "Deployment System",            "group": "admin",      "icon": "🚀", "port": 0,     "desc": "CI/CD, triển khai tự động", "path": "39_DEPLOY"},
    {"code": "TRANSLATION","name": "Internationalization System",  "group": "admin",      "icon": "🌏", "port": 0,     "desc": "Đa ngôn ngữ (i18n)", "path": "40_TRANSLATION"},
    {"code": "PAYMENT",    "name": "Payment/Billing System",       "group": "admin",      "icon": "💳", "port": 0,     "desc": "Thanh toán, hóa đơn", "path": "41_PAYMENT"},

    # ===== HỆ THỐNG PHỤ TRỢ (41-43) =====
    {"code": "TESTS",      "name": "Testing System",               "group": "support",    "icon": "🧪", "port": 0,     "desc": "Unit tests, automation", "path": "42_TESTS"},
    {"code": "DOCS",       "name": "Documentation System",         "group": "support",    "icon": "📖", "port": 0,     "desc": "Tài liệu kỹ thuật", "path": "43_DOCS"},
    {"code": "SCRIPTS",    "name": "Scripts System",               "group": "support",    "icon": "📜", "port": 0,     "desc": "Scripts build, deploy", "path": "44_SCRIPTS"},
]

# HUB được định nghĩa như một hệ thống tích hợp đặc biệt (10_HUB)
HUB_SYSTEM = {
    "code": "HUB", "name": "Service Hub", "group": "integration",
    "icon": "🔗", "port": 8001, "desc": "Hub tích hợp 43 hệ thống", "path": "10_HUB"
}
