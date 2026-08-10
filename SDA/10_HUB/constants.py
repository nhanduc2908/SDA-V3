"""
CONSTANTS - Hằng số chung cho HUB Control Plane
"""

# ============================================================
# SYSTEM GROUPS (chuẩn hóa nhóm hệ thống)
# ============================================================
SYSTEM_GROUPS = {
    "core":       "CORE",       # Hệ thống lõi
    "interface":  "UI",         # Giao diện
    "security":   "SEC",        # Bảo mật
    "data":       "DATA",       # Dữ liệu
    "document":   "DOC",        # Tài liệu
    "workflow":   "WF",         # Quy trình
    "monitoring": "MON",        # Giám sát
    "integration":"INT",        # Tích hợp
    "admin":      "ADM",        # Quản trị
    "support":    "SUP",        # Phụ trợ
    "platform":   "PLT",        # Platform Intelligence (45-47)
    "secureops":  "SRO",        # Secure Operations (48)
    "doctintel":  "DCI",        # Document Intelligence (49-50)
    "ctrlops":    "CTRL",       # Control Support (51-54)
    "sva":        "SVA",        # Validation & Assurance (55)
}

# Thứ tự nhóm chuẩn
GROUP_ORDER = [
    "core", "interface", "security", "data", "document",
    "workflow", "monitoring", "integration", "admin", "support",
    "platform", "secureops", "doctintel", "ctrlops", "sva",
]

# Meta hiển thị nhóm
GROUP_META = {
    "core":       {"label": "Hệ thống lõi",          "icon": "🏗️"},
    "interface":  {"label": "Giao diện",             "icon": "🖥️"},
    "security":   {"label": "Bảo mật",               "icon": "🛡️"},
    "data":       {"label": "Dữ liệu",               "icon": "📊"},
    "document":   {"label": "Tài liệu",              "icon": "📂"},
    "workflow":   {"label": "Quy trình",             "icon": "🔄"},
    "monitoring": {"label": "Giám sát",              "icon": "📡"},
    "integration":{"label": "Tích hợp",              "icon": "🔌"},
    "admin":      {"label": "Quản trị",              "icon": "🛠️"},
    "support":    {"label": "Phụ trợ",               "icon": "🧪"},
    "platform":   {"label": "Platform Intelligence", "icon": "🧠"},
    "secureops":  {"label": "Secure Operations",     "icon": "🔐"},
    "doctintel":  {"label": "Document Intelligence", "icon": "🧬"},
    "ctrlops":    {"label": "Control Operations",    "icon": "🎛️"},
    "sva":        {"label": "Validation & Assurance","icon": "✅"},
}

# ============================================================
# EVENT TYPES (chuẩn hóa)
# ============================================================
EVENT_SYSTEM_LIFECYCLE = [
    "SYSTEM_STARTED",
    "SYSTEM_STOPPED",
    "SYSTEM_RESTARTED",
    "SYSTEM_ENABLED",
    "SYSTEM_DISABLED",
    "SYSTEM_RELOADED",
]

EVENT_HEALTH = [
    "HEALTH_CHANGED",
    "HEALTH_DEGRADED",
    "HEALTH_RECOVERED",
    "HEALTH_OFFLINE",
]

EVENT_DEPENDENCY = [
    "DEPENDENCY_ADDED",
    "DEPENDENCY_REMOVED",
    "DEPENDENCY_CYCLE_DETECTED",
    "DEPENDENCY_BROKEN",
]

EVENT_GENERIC = [
    "REGISTRY_UPDATED",
    "PERMISSION_CHANGED",
    "NAVIGATION_UPDATED",
    "CONFIG_CHANGED",
]

ALL_EVENT_TYPES = (
    EVENT_SYSTEM_LIFECYCLE
    + EVENT_HEALTH
    + EVENT_DEPENDENCY
    + EVENT_GENERIC
)

# ============================================================
# LIFECYCLE STATES (chuẩn hóa)
# ============================================================
LIFECYCLE_STATES = [
    "DISCOVERED",
    "REGISTERED",
    "LOADING",
    "STARTING",
    "RUNNING",
    "DEGRADED",
    "STOPPING",
    "STOPPED",
    "DISABLED",
    "ERROR",
]

LIFECYCLE_ACTIONS = ["start", "stop", "restart", "reload", "enable", "disable"]

# ============================================================
# HEALTH STATUSES (chuẩn hóa)
# ============================================================
HEALTH_STATUSES = [
    "online",
    "degraded",
    "offline",
    "unknown",
]

# ============================================================
# RBAC / ROLES (chuẩn hóa)
# ============================================================
ROLES = [
    "super_admin",
    "system_admin",
    "security_admin",
    "dba",
    "operations_manager",
    "team_leader",
    "analyst",
    "operator",
    "user",
    "guest",
]

# ============================================================
# CÁC HỆ THỐNG NỀN TẢNG (dependency phải hướng về đây)
# ============================================================
FOUNDATION_SYSTEMS = ["CORE", "DATABASE", "SHARED", "CONFIG", "API", "HUB"]

# ============================================================
# VERSION / TỔNG QUAN
# ============================================================
HUB_VERSION = "3.0.0"
HUB_NAME = "SDA HUB Control Plane"
DEFAULT_PORT = 8001
