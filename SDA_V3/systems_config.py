"""
SDA Systems Configuration - 43 Systems
Kết nối các hệ thống vào Dashboard
"""

# ============================================================
# 43 HỆ THỐNG SDA
# ============================================================

SYSTEMS_43 = {
    # ===== CORE SYSTEMS (5) =====
    "CORE": {
        "code": "CORE",
        "name": "Core System",
        "category": "Core",
        "icon": "⚡",
        "color": "#64ffda",
        "description": "Lõi dùng chung, xử lý logic nền tảng",
        "path": "00_CORE"
    },
    "DATABASE": {
        "code": "DATABASE",
        "name": "Database System",
        "category": "Core",
        "icon": "🗄️",
        "color": "#4fc3f7",
        "description": "Kết nối & quản lý CSDL",
        "path": "01_DATABASE"
    },
    "API": {
        "code": "API",
        "name": "API Gateway",
        "category": "Core",
        "icon": "🌐",
        "color": "#81c784",
        "description": "Tập trung routing, authentication",
        "path": "02_API"
    },
    "SHARED": {
        "code": "SHARED",
        "name": "Shared Library",
        "category": "Core",
        "icon": "📚",
        "color": "#ffb74d",
        "description": "Thư viện dùng chung",
        "path": "03_SHARED"
    },
    "CONFIG": {
        "code": "CONFIG",
        "name": "Configuration System",
        "category": "Core",
        "icon": "⚙️",
        "color": "#90a4ae",
        "description": "Quản lý cấu hình hệ thống",
        "path": "04_CONFIG"
    },
    
    # ===== INTERFACE SYSTEMS (4) =====
    "GUI": {
        "code": "GUI",
        "name": "Desktop Application",
        "category": "Interface",
        "icon": "🖥️",
        "color": "#ce93d8",
        "description": "Giao diện desktop (PySide6)",
        "path": "05_GUI"
    },
    "WUI": {
        "code": "WUI",
        "name": "Web Application",
        "category": "Interface",
        "icon": "🌍",
        "color": "#4dd0e1",
        "description": "Giao diện web (FastAPI)",
        "path": "06_WUI"
    },
    "DASHBOARD": {
        "code": "DASHBOARD",
        "name": "Dashboard System",
        "category": "Interface",
        "icon": "📊",
        "color": "#ff8a65",
        "description": "Tổng hợp KPI, biểu đồ real-time",
        "path": "07_DASHBOARD"
    },
    "MOBILE": {
        "code": "MOBILE",
        "name": "Mobile Application",
        "category": "Interface",
        "icon": "📱",
        "color": "#4fc3f7",
        "description": "Ứng dụng di động (React Native)",
        "path": "08_MOBILE"
    },
    
    # ===== SECURITY SYSTEMS (6) =====
    "SOC": {
        "code": "SOC",
        "name": "Security Operations Center",
        "category": "Security",
        "icon": "🛡️",
        "color": "#ef5350",
        "description": "Giám sát an ninh, phát hiện xâm nhập",
        "path": "09_SOC"
    },
    "SECURITY": {
        "code": "SECURITY",
        "name": "Security System",
        "category": "Security",
        "icon": "🔒",
        "color": "#ffd54f",
        "description": "Mã hóa, MFA, bảo mật ứng dụng",
        "path": "10_SECURITY"
    },
    "UMS": {
        "code": "UMS",
        "name": "User Management System",
        "category": "Security",
        "icon": "👤",
        "color": "#81c784",
        "description": "Quản lý người dùng, nhóm",
        "path": "11_UMS"
    },
    "AMS": {
        "code": "AMS",
        "name": "Access Management System",
        "category": "Security",
        "icon": "🔑",
        "color": "#ffb74d",
        "description": "Phân quyền truy cập (RBAC)",
        "path": "12_AMS"
    },
    "AUD": {
        "code": "AUD",
        "name": "Audit System",
        "category": "Security",
        "icon": "📝",
        "color": "#90a4ae",
        "description": "Kiểm tra, theo dõi hành vi",
        "path": "13_AUD"
    },
    "LOG": {
        "code": "LOG",
        "name": "Logging System",
        "category": "Security",
        "icon": "📋",
        "color": "#78909c",
        "description": "Thu thập, quản lý log tập trung",
        "path": "14_LOG"
    },
    
    # ===== DATA SYSTEMS (4) =====
    "DBADC": {
        "code": "DBADC",
        "name": "Database Analytics & Data Center",
        "category": "Data",
        "icon": "🏛️",
        "color": "#4dd0e1",
        "description": "Data Warehouse, ETL",
        "path": "15_DBADC"
    },
    "SDAIS": {
        "code": "SDAIS",
        "name": "Smart Data Analytics Intelligent System",
        "category": "Data",
        "icon": "🧠",
        "color": "#ce93d8",
        "description": "AI/ML, phân tích thông minh",
        "path": "16_SDAIS"
    },
    "ANALYTICS": {
        "code": "ANALYTICS",
        "name": "Analytics System",
        "category": "Data",
        "icon": "📈",
        "color": "#ff8a65",
        "description": "Thống kê, dashboard nghiệp vụ",
        "path": "17_ANALYTICS"
    },
    "SEARCH": {
        "code": "SEARCH",
        "name": "Search System",
        "category": "Data",
        "icon": "🔍",
        "color": "#81c784",
        "description": "Tìm kiếm nâng cao (Elasticsearch)",
        "path": "18_SEARCH"
    },
    
    # ===== DOCUMENT SYSTEMS (5) =====
    "DMS": {
        "code": "DMS",
        "name": "Document Management System",
        "category": "Document",
        "icon": "📄",
        "color": "#ffd54f",
        "description": "Quản lý văn bản, tài liệu",
        "path": "19_DMS"
    },
    "FMS": {
        "code": "FMS",
        "name": "File Management System",
        "category": "Document",
        "icon": "📁",
        "color": "#ffb74d",
        "description": "Quản lý file, lưu trữ",
        "path": "20_FMS"
    },
    "KMS": {
        "code": "KMS",
        "name": "Knowledge Management System",
        "category": "Document",
        "icon": "📚",
        "color": "#90a4ae",
        "description": "Quản lý tri thức, wiki",
        "path": "21_KMS"
    },
    "RMS": {
        "code": "RMS",
        "name": "Report Management System",
        "category": "Document",
        "icon": "📊",
        "color": "#4dd0e1",
        "description": "Tạo, xuất báo cáo",
        "path": "22_RMS"
    },
    "EXIM": {
        "code": "EXIM",
        "name": "Export/Import System",
        "category": "Document",
        "icon": "🔄",
        "color": "#81c784",
        "description": "Xuất nhập dữ liệu hàng loạt",
        "path": "23_EXIM"
    },
    
    # ===== WORKFLOW SYSTEMS (4) =====
    "WFS": {
        "code": "WFS",
        "name": "Workflow System",
        "category": "Workflow",
        "icon": "🔄",
        "color": "#64ffda",
        "description": "Quản lý quy trình, phê duyệt",
        "path": "24_WFS"
    },
    "TASK": {
        "code": "TASK",
        "name": "Task Management System",
        "category": "Workflow",
        "icon": "✅",
        "color": "#81c784",
        "description": "Quản lý công việc, tiến độ",
        "path": "25_TASK"
    },
    "SCHEDULER": {
        "code": "SCHEDULER",
        "name": "Scheduler System",
        "category": "Workflow",
        "icon": "⏰",
        "color": "#ffb74d",
        "description": "Lên lịch tác vụ tự động",
        "path": "26_SCHEDULER"
    },
    "QUEUE": {
        "code": "QUEUE",
        "name": "Queue System",
        "category": "Workflow",
        "icon": "📤",
        "color": "#90a4ae",
        "description": "Xử lý bất đồng bộ",
        "path": "27_QUEUE"
    },
    
    # ===== MONITORING SYSTEMS (5) =====
    "MON": {
        "code": "MON",
        "name": "Monitoring System",
        "category": "Monitoring",
        "icon": "📡",
        "color": "#4dd0e1",
        "description": "Giám sát hệ thống, performance",
        "path": "28_MON"
    },
    "NOC": {
        "code": "NOC",
        "name": "Network Operations Center",
        "category": "Monitoring",
        "icon": "🌐",
        "color": "#81c784",
        "description": "Giám sát mạng, kết nối",
        "path": "29_NOC"
    },
    "ROC": {
        "code": "ROC",
        "name": "Resource Optimization Center",
        "category": "Monitoring",
        "icon": "⚡",
        "color": "#ffd54f",
        "description": "Tối ưu tài nguyên, scaling",
        "path": "30_ROC"
    },
    "NTS": {
        "code": "NTS",
        "name": "Notification System",
        "category": "Monitoring",
        "icon": "🔔",
        "color": "#ff8a65",
        "description": "Thông báo (Email, SMS, Push)",
        "path": "31_NTS"
    },
    "BRS": {
        "code": "BRS",
        "name": "Backup & Recovery System",
        "category": "Monitoring",
        "icon": "💾",
        "color": "#90a4ae",
        "description": "Sao lưu, phục hồi dữ liệu",
        "path": "32_BRS"
    },
    
    # ===== INTEGRATION SYSTEMS (3) =====
    "INT": {
        "code": "INT",
        "name": "Integration System",
        "category": "Integration",
        "icon": "🔌",
        "color": "#ce93d8",
        "description": "Kết nối hệ thống bên ngoài",
        "path": "33_INT"
    },
    "PLUGINS": {
        "code": "PLUGINS",
        "name": "Plugin System",
        "category": "Integration",
        "icon": "🧩",
        "color": "#ffb74d",
        "description": "Quản lý plugin mở rộng",
        "path": "34_PLUGINS"
    },
    "CACHE": {
        "code": "CACHE",
        "name": "Cache System",
        "category": "Integration",
        "icon": "⚡",
        "color": "#4dd0e1",
        "description": "Bộ nhớ đệm (Redis)",
        "path": "35_CACHE"
    },
    
    # ===== ADMIN SYSTEMS (4) =====
    "ADMIN": {
        "code": "ADMIN",
        "name": "Administration System",
        "category": "Admin",
        "icon": "🛠️",
        "color": "#ef5350",
        "description": "Quản trị hệ thống",
        "path": "36_ADMIN"
    },
    "DEPLOY": {
        "code": "DEPLOY",
        "name": "Deployment System",
        "category": "Admin",
        "icon": "🚀",
        "color": "#81c784",
        "description": "CI/CD, triển khai tự động",
        "path": "37_DEPLOY"
    },
    "TRANSLATION": {
        "code": "TRANSLATION",
        "name": "Internationalization System",
        "category": "Admin",
        "icon": "🌍",
        "color": "#ffd54f",
        "description": "Đa ngôn ngữ (i18n)",
        "path": "38_TRANSLATION"
    },
    "PAYMENT": {
        "code": "PAYMENT",
        "name": "Payment/Billing System",
        "category": "Admin",
        "icon": "💰",
        "color": "#ff8a65",
        "description": "Thanh toán, hóa đơn",
        "path": "39_PAYMENT"
    },
    
    # ===== SUPPORTING SYSTEMS (3) =====
    "TESTS": {
        "code": "TESTS",
        "name": "Testing System",
        "category": "Support",
        "icon": "🧪",
        "color": "#ce93d8",
        "description": "Unit tests, automation",
        "path": "40_TESTS"
    },
    "DOCS": {
        "code": "DOCS",
        "name": "Documentation System",
        "category": "Support",
        "icon": "📖",
        "color": "#90a4ae",
        "description": "Tài liệu kỹ thuật",
        "path": "41_DOCS"
    },
    "SCRIPTS": {
        "code": "SCRIPTS",
        "name": "Scripts System",
        "category": "Support",
        "icon": "📜",
        "color": "#78909c",
        "description": "Scripts build, deploy",
        "path": "42_SCRIPTS"
    }
}

# ============================================================
# HÀM LẤY THÔNG TIN HỆ THỐNG
# ============================================================

def get_system(code):
    """Lấy thông tin hệ thống theo mã"""
    return SYSTEMS_43.get(code)

def get_systems_by_category(category):
    """Lấy danh sách hệ thống theo danh mục"""
    return {k: v for k, v in SYSTEMS_43.items() if v["category"] == category}

def get_all_systems():
    """Lấy tất cả hệ thống"""
    return SYSTEMS_43

def get_system_count():
    """Đếm số hệ thống"""
    return len(SYSTEMS_43)

def get_categories():
    """Lấy danh sách danh mục"""
    categories = {}
    for system in SYSTEMS_43.values():
        cat = system["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(system["code"])
    return categories

# ============================================================
# THỐNG KÊ
# ============================================================

CATEGORY_NAMES = {
    "Core": "🏗️ Hệ thống lõi",
    "Interface": "🖥️ Hệ thống giao diện",
    "Security": "🛡️ Hệ thống bảo mật",
    "Data": "📊 Hệ thống dữ liệu",
    "Document": "📂 Hệ thống tài liệu",
    "Workflow": "🔄 Hệ thống quy trình",
    "Monitoring": "📡 Hệ thống giám sát",
    "Integration": "🔌 Hệ thống tích hợp",
    "Admin": "🛠️ Hệ thống quản trị",
    "Support": "🧪 Hệ thống phụ trợ"
}