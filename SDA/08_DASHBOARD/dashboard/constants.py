"""Constants — Hằng số dùng chung cho Dashboard System SDA."""

from __future__ import annotations

from enum import Enum

# =====================================================================
# THÔNG TIN ỨNG DỤNG
# =====================================================================
APP_NAME = "SDA Dashboard"
APP_VERSION = "1.0.0"
ORG_NAME = "SDA"
ORG_DOMAIN = "sda.local"

# =====================================================================
# CẤU HÌNH MẶC ĐỊNH
# =====================================================================
DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 8081
DEFAULT_API_URL = "http://localhost:8000"
DEFAULT_REFRESH_INTERVAL_MS = 30_000
DEFAULT_ALERT_LIMIT = 50
DEFAULT_ACTIVITY_LIMIT = 100

# =====================================================================
# ENUMS
# =====================================================================
class SystemStatus(str, Enum):
    """Trạng thái hệ thống."""

    RUNNING = "running"
    STOPPED = "stopped"
    DEGRADED = "degraded"
    MAINTENANCE = "maintenance"
    UNKNOWN = "unknown"


class UserRole(str, Enum):
    """Vai trò người dùng."""

    ADMIN = "admin"
    MANAGER = "manager"
    USER = "user"
    VIEWER = "viewer"


class AlertSeverity(str, Enum):
    """Mức độ cảnh báo."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class ActivityType(str, Enum):
    """Loại hoạt động."""

    LOGIN = "login"
    LOGOUT = "logout"
    SYSTEM_UPDATE = "system_update"
    ALERT_CREATED = "alert_created"
    ALERT_RESOLVED = "alert_resolved"
    CONFIG_CHANGE = "config_change"
    DATA_SYNC = "data_sync"
    BACKUP = "backup"


class ThemeMode(str, Enum):
    """Chế độ giao diện."""

    DARK = "dark"
    LIGHT = "light"
    AUTO = "auto"


class Language(str, Enum):
    """Ngôn ngữ."""

    VIETNAMESE = "vi"
    ENGLISH = "en"


# Giá trị mặc định cho giao diện (phụ thuộc enum, phải khai báo sau)
DEFAULT_THEME = ThemeMode.DARK
DEFAULT_LANGUAGE = Language.VIETNAMESE

# Danh sách trạng thái hệ thống (cho filter)
SYSTEM_STATUS = [status.value for status in SystemStatus]

# Danh sách mức độ cảnh báo (cho filter)
ALERT_SEVERITIES = [severity.value for severity in AlertSeverity]

# =====================================================================
# 44 HỆ THỐNG SDA
# =====================================================================
SYSTEMS = [
    # (code, name, group, description)
    ("01", "CORE", "Hệ thống lõi", "Core System - Lõi dùng chung, xử lý logic nền tảng"),
    ("02", "DATABASE", "Hệ thống lõi", "Database System - Quản lý kết nối và thao tác CSDL"),
    ("03", "API", "Hệ thống lõi", "API Gateway - Cổng điều phối API cho toàn bộ hệ thống"),
    ("04", "SHARED", "Hệ thống lõi", "Shared Libraries - Thư viện dùng chung"),
    ("05", "CONFIG", "Hệ thống lõi", "Configuration System - Quản lý cấu hình"),
    ("06", "GUI", "Giao diện", "Desktop Application - Giao diện desktop (PySide6)"),
    ("07", "WUI", "Giao diện", "Web Application - Giao diện web (FastAPI)"),
    ("08", "DASHBOARD", "Giao diện", "Dashboard - Bảng điều khiển trực quan"),
    ("09", "MOBILE", "Giao diện", "Mobile Application - Ứng dụng di động"),
    ("10", "HUB", "Kết nối", "Integration Hub - Trung tâm tích hợp"),
    ("11", "INT", "Kết nối", "Integration System - Hệ thống tích hợp"),
    ("12", "PLUGINS", "Kết nối", "Plugin System - Hệ thống plugin"),
    ("13", "CACHE", "Kết nối", "Cache System - Bộ nhớ đệm (Redis)"),
    ("14", "SOC", "Bảo mật", "Security Operations Center - Trung tâm an ninh"),
    ("15", "SECURITY", "Bảo mật", "Security System - Hệ thống bảo mật"),
    ("16", "UMS", "Bảo mật", "User Management System - Quản lý người dùng"),
    ("17", "AMS", "Bảo mật", "Access Management System - Quản lý truy cập"),
    ("18", "AUD", "Bảo mật", "Audit System - Hệ thống kiểm toán"),
    ("19", "LOG", "Bảo mật", "Log System - Hệ thống log"),
    ("20", "DBADC", "Dữ liệu", "Data Analytics Data Center - Kho dữ liệu, ETL"),
    ("21", "SDAIS", "Dữ liệu", "Smart Data Analytics Intelligent - AI/ML"),
    ("22", "ANALYTICS", "Dữ liệu", "Analytics System - Thống kê, báo cáo xu hướng"),
    ("23", "SEARCH", "Dữ liệu", "Search System - Tìm kiếm nâng cao"),
    ("24", "DMS", "Tài liệu", "Document Management - Quản lý văn bản"),
    ("25", "FMS", "Tài liệu", "File Management - Quản lý file"),
    ("26", "KMS", "Tài liệu", "Knowledge Management - Quản lý tri thức"),
    ("27", "RMS", "Tài liệu", "Report Management - Tạo, xuất báo cáo"),
    ("28", "EXIM", "Tài liệu", "Export/Import - Xuất nhập dữ liệu hàng loạt"),
    ("29", "WFS", "Quy trình", "Workflow System - Quản lý quy trình"),
    ("30", "TASK", "Quy trình", "Task Management - Quản lý công việc"),
    ("31", "SCHEDULER", "Quy trình", "Scheduler - Lên lịch tác vụ tự động"),
    ("32", "QUEUE", "Quy trình", "Queue System - Xử lý bất đồng bộ"),
    ("33", "MON", "Giám sát", "Monitoring - Giám sát hệ thống"),
    ("34", "NOC", "Giám sát", "Network Operations Center - Giám sát mạng"),
    ("35", "ROC", "Giám sát", "Resource Optimization - Tối ưu tài nguyên"),
    ("36", "NTS", "Giám sát", "Notification System - Thông báo"),
    ("37", "BRS", "Giám sát", "Backup & Recovery - Sao lưu, phục hồi"),
    ("38", "ADMIN", "Quản trị", "Administration - Quản trị hệ thống"),
    ("39", "DEPLOY", "Quản trị", "Deployment - CI/CD, triển khai tự động"),
    ("40", "TRANSLATION", "Quản trị", "Internationalization - Đa ngôn ngữ i18n"),
    ("41", "PAYMENT", "Quản trị", "Payment/Billing - Thanh toán, hóa đơn"),
    ("42", "TESTS", "Phụ trợ", "Testing System - Kiểm thử"),
    ("43", "DOCS", "Phụ trợ", "Documentation - Tài liệu kỹ thuật"),
    ("44", "SCRIPTS", "Phụ trợ", "Scripts System - Scripts build, deploy"),
]

# =====================================================================
# MÀU SẮC
# =====================================================================
STATUS_COLORS = {
    SystemStatus.RUNNING: "#22c55e",
    SystemStatus.STOPPED: "#ef4444",
    SystemStatus.DEGRADED: "#f59e0b",
    SystemStatus.MAINTENANCE: "#3b82f6",
    SystemStatus.UNKNOWN: "#6b7280",
}

SEVERITY_COLORS = {
    AlertSeverity.CRITICAL: "#ef4444",
    AlertSeverity.HIGH: "#f97316",
    AlertSeverity.MEDIUM: "#f59e0b",
    AlertSeverity.LOW: "#3b82f6",
    AlertSeverity.INFO: "#6b7280",
}

CHART_COLORS = [
    "#89b4fa", "#a6e3a1", "#f9e2af", "#f38ba8",
    "#cba6f7", "#94e2d5", "#fab387", "#eba0ac",
    "#b4befe", "#74c7ec",
]

ROLE_COLORS = {
    UserRole.ADMIN: "#ef4444",
    UserRole.MANAGER: "#f59e0b",
    UserRole.USER: "#3b82f6",
    UserRole.VIEWER: "#6b7280",
}

# =====================================================================
# TÀI KHOẢN DEMO
# =====================================================================
DEMO_USERS = {
    "admin": {
        "password": "admin123",
        "full_name": "Quản trị viên",
        "email": "admin@sda.local",
        "role": UserRole.ADMIN,
        "is_active": True,
    },
    "user": {
        "password": "user123",
        "full_name": "Người dùng",
        "email": "user@sda.local",
        "role": UserRole.USER,
        "is_active": True,
    },
}
