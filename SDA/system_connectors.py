
# ============================================================
# system_connectors.py - Kết nối giữa các hệ thống SDA
# ============================================================

import os
import sys
from pathlib import Path

# Định nghĩa các hệ thống
SYSTEMS = {
    # Core Systems
    "CORE": {"code": "00_CORE", "name": "Core System"},
    "DATABASE": {"code": "01_DATABASE", "name": "Database System"},
    "API": {"code": "02_API", "name": "API Gateway"},
    "SHARED": {"code": "03_SHARED", "name": "Shared Library"},
    "CONFIG": {"code": "04_CONFIG", "name": "Configuration System"},
    
    # Interface Systems
    "GUI": {"code": "05_GUI", "name": "Desktop Application"},
    "WUI": {"code": "06_WUI", "name": "Web Application"},
    "DASHBOARD": {"code": "07_DASHBOARD", "name": "Dashboard System"},
    "MOBILE": {"code": "08_MOBILE", "name": "Mobile Application"},
    
    # Security Systems
    "SOC": {"code": "09_SOC", "name": "Security Operations Center"},
    "SECURITY": {"code": "10_SECURITY", "name": "Security System"},
    "UMS": {"code": "11_UMS", "name": "User Management System"},
    "AMS": {"code": "12_AMS", "name": "Access Management System"},
    "AUD": {"code": "13_AUD", "name": "Audit System"},
    "LOG": {"code": "14_LOG", "name": "Logging System"},
    
    # Data Systems
    "DBADC": {"code": "15_DBADC", "name": "Database Analytics & Data Center"},
    "SDAIS": {"code": "16_SDAIS", "name": "Smart Data Analytics Intelligent System"},
    "ANALYTICS": {"code": "17_ANALYTICS", "name": "Analytics System"},
    "SEARCH": {"code": "18_SEARCH", "name": "Search System"},
    
    # Document Systems
    "DMS": {"code": "19_DMS", "name": "Document Management System"},
    "FMS": {"code": "20_FMS", "name": "File Management System"},
    "KMS": {"code": "21_KMS", "name": "Knowledge Management System"},
    "RMS": {"code": "22_RMS", "name": "Report Management System"},
    "EXIM": {"code": "23_EXIM", "name": "Export/Import System"},
    
    # Workflow Systems
    "WFS": {"code": "24_WFS", "name": "Workflow System"},
    "TASK": {"code": "25_TASK", "name": "Task Management System"},
    "SCHEDULER": {"code": "26_SCHEDULER", "name": "Scheduler System"},
    "QUEUE": {"code": "27_QUEUE", "name": "Queue System"},
    
    # Monitoring Systems
    "MON": {"code": "28_MON", "name": "Monitoring System"},
    "NOC": {"code": "29_NOC", "name": "Network Operations Center"},
    "ROC": {"code": "30_ROC", "name": "Resource Optimization Center"},
    "NTS": {"code": "31_NTS", "name": "Notification System"},
    "BRS": {"code": "32_BRS", "name": "Backup & Recovery System"},
    
    # Integration Systems
    "INT": {"code": "33_INT", "name": "Integration System"},
    "PLUGINS": {"code": "34_PLUGINS", "name": "Plugin System"},
    "CACHE": {"code": "35_CACHE", "name": "Cache System"},
    
    # Admin Systems
    "ADMIN": {"code": "36_ADMIN", "name": "Administration System"},
    "DEPLOY": {"code": "37_DEPLOY", "name": "Deployment System"},
    "TRANSLATION": {"code": "38_TRANSLATION", "name": "Internationalization System"},
    "PAYMENT": {"code": "39_PAYMENT", "name": "Payment/Billing System"},
    
    # Supporting Systems
    "TESTS": {"code": "40_TESTS", "name": "Testing System"},
    "DOCS": {"code": "41_DOCS", "name": "Documentation System"},
    "SCRIPTS": {"code": "42_SCRIPTS", "name": "Scripts System"}
}

# Định nghĩa kết nối giữa các hệ thống
CONNECTIONS = {
    # Core connections
    "CORE": ["DATABASE", "API", "SHARED", "CONFIG"],
    "DATABASE": ["CORE", "DBADC", "LOG", "BRS"],
    "API": ["CORE", "SECURITY", "UMS", "LOG"],
    
    # Security connections
    "SECURITY": ["UMS", "AMS", "AUD", "LOG", "SOC"],
    "UMS": ["SECURITY", "AMS", "AUD", "LOG"],
    "AMS": ["SECURITY", "UMS", "AUD", "LOG"],
    "AUD": ["SECURITY", "UMS", "AMS", "LOG"],
    "LOG": ["ALL"],
    "SOC": ["SECURITY", "LOG", "MON", "NTS"],
    
    # Data connections
    "DBADC": ["DATABASE", "SDAIS", "ANALYTICS", "REPORT"],
    "SDAIS": ["DBADC", "ANALYTICS", "SEARCH", "REPORT"],
    "ANALYTICS": ["DBADC", "SDAIS", "DASHBOARD", "RMS"],
    "SEARCH": ["DBADC", "SDAIS", "DMS", "KMS"],
    
    # Document connections
    "DMS": ["FMS", "KMS", "RMS", "SEARCH"],
    "FMS": ["DMS", "KMS", "EXIM", "BRS"],
    "KMS": ["DMS", "FMS", "SEARCH", "RMS"],
    "RMS": ["DMS", "KMS", "ANALYTICS", "EXIM"],
    "EXIM": ["DMS", "FMS", "RMS", "DATABASE"],
    
    # Workflow connections
    "WFS": ["TASK", "SCHEDULER", "QUEUE", "UMS"],
    "TASK": ["WFS", "SCHEDULER", "UMS", "NTS"],
    "SCHEDULER": ["WFS", "TASK", "QUEUE", "MON"],
    "QUEUE": ["WFS", "SCHEDULER", "INT", "CACHE"],
    
    # Monitoring connections
    "MON": ["NOC", "ROC", "LOG", "NTS"],
    "NOC": ["MON", "ROC", "INT", "CACHE"],
    "ROC": ["MON", "NOC", "ANALYTICS", "DEPLOY"],
    "NTS": ["MON", "TASK", "UMS", "PAYMENT"],
    "BRS": ["DATABASE", "FMS", "DEPLOY", "MON"],
    
    # Integration connections
    "INT": ["QUEUE", "CACHE", "API", "LOG"],
    "PLUGINS": ["CORE", "API", "GUI", "WUI"],
    "CACHE": ["INT", "QUEUE", "DATABASE", "API"],
    
    # Admin connections
    "ADMIN": ["UMS", "AMS", "AUD", "CONFIG"],
    "DEPLOY": ["ADMIN", "BRS", "ROC", "MON"],
    "TRANSLATION": ["GUI", "WUI", "MOBILE", "DOCS"],
    "PAYMENT": ["UMS", "NTS", "ADMIN", "LOG"],
    
    # Supporting connections
    "TESTS": ["ALL"],
    "DOCS": ["ALL"],
    "SCRIPTS": ["DEPLOY", "ADMIN"]
}

def get_system_info(system_code):
    """Lấy thông tin hệ thống"""
    return SYSTEMS.get(system_code, None)

def get_system_connections(system_code):
    """Lấy danh sách kết nối của hệ thống"""
    return CONNECTIONS.get(system_code, [])

def get_all_systems():
    """Lấy danh sách tất cả hệ thống"""
    return list(SYSTEMS.keys())

def get_systems_by_category():
    """Lấy hệ thống theo danh mục"""
    categories = {}
    for code, info in SYSTEMS.items():
        # Lấy category từ code
        prefix = code.split("_")[0] if "_" in code else code
        category = "Unknown"
        for key in ["CORE", "DATABASE", "API", "SHARED", "CONFIG"]:
            if prefix in [k for k in SYSTEMS.keys() if k.startswith(prefix)]:
                category = "Core"
                break
        # ... (có thể mở rộng)
        if category not in categories:
            categories[category] = []
        categories[category].append(code)
    return categories

def init_system_connectors():
    """Khởi tạo kết nối giữa các hệ thống"""
    print("=" * 50)
    print("KẾT NỐI HỆ THỐNG SDA")
    print("=" * 50)
    print(f"Tổng số hệ thống: {len(SYSTEMS)}")
    print("")
    
    # Thống kê kết nối
    total_connections = 0
    for system, connections in CONNECTIONS.items():
        total_connections += len(connections)
    
    print(f"Tổng số kết nối: {total_connections}")
    print("=" * 50)
    
    # In chi tiết kết nối
    for system, connections in CONNECTIONS.items():
        if system != "ALL":
            info = SYSTEMS.get(system, {})
            conn_names = []
            for conn in connections:
                if conn == "ALL":
                    conn_names.append("Tất cả hệ thống")
                else:
                    conn_info = SYSTEMS.get(conn, {})
                    conn_names.append(conn_info.get("name", conn))
            print(f"\n📌 {info.get('name', system)}:")
            for conn in conn_names:
                print(f"   → {conn}")
    
    return True

if __name__ == "__main__":
    init_system_connectors()
